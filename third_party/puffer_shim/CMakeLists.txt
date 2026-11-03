# Builds puffer_adapter from the vendored, UNMODIFIED StanfordSNR/puffer@7694567 sources (third_party/manifest14.json)
# plus the I/O-only stand-in headers in include/ (owner Q12 default). Nothing upstream is copied or patched: the
# vendored files are compiled in place; include/ shadows only ws_client.hh, channel.hh and config.h, which live in
# Puffer's media server (src/media-server is NOT on the include path).
#
#   cmake -S third_party/puffer_shim -B third_party/puffer_shim/build -DPUFFER_TTP=ON -DTORCH_DIR=$(python -c 'import torch,os;print(os.path.dirname(torch.__file__))')
#   cmake --build third_party/puffer_shim/build -j2
#
# apt: libyaml-cpp-dev (0.8.0), nlohmann-json3-dev (3.11.3, = Puffer's json.upstream submodule's single header).
# Torch: the libtorch inside the installed torch wheel (download.pytorch.org is blocked by the proxy); CPU library only.
cmake_minimum_required(VERSION 3.16)
project(puffer_adapter CXX)
# Puffer builds with -std=c++17 (configure.ac:10); the torch 2.14 headers require C++20 (ATen/ATen.h:5), so the whole
# adapter is compiled as C++20 (the vendored files compile unchanged under it).
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()
set(CMAKE_CXX_FLAGS_RELEASE "-O2")   # Puffer's configure default optimisation (-O2), no -ffast-math

option(PUFFER_TTP "build puffer_ttp (Fugu) with libtorch" ON)
set(PUFFER_SRC "${CMAKE_CURRENT_SOURCE_DIR}/../StanfordSNR/puffer@7694567162669c9067123bcf09c7f1a712f42e7e/src")

find_package(yaml-cpp REQUIRED)
set(SOURCES adapter.cc ${PUFFER_SRC}/abr/abr_algo.cc ${PUFFER_SRC}/abr/linear_bba.cc ${PUFFER_SRC}/abr/mpc.cc
            ${PUFFER_SRC}/util/media_formats.cc)
if(PUFFER_TTP)
  list(APPEND SOURCES ${PUFFER_SRC}/abr/puffer.cc ${PUFFER_SRC}/abr/puffer_ttp.cc)
endif()
add_executable(puffer_adapter ${SOURCES})
target_include_directories(puffer_adapter PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/include ${PUFFER_SRC}/abr ${PUFFER_SRC}/util)
target_include_directories(puffer_adapter SYSTEM PRIVATE /usr/include/nlohmann)
target_compile_options(puffer_adapter PRIVATE -pthread)
target_link_libraries(puffer_adapter PRIVATE yaml-cpp pthread)
if(PUFFER_TTP)
  if(NOT TORCH_DIR)
    message(FATAL_ERROR "set -DTORCH_DIR=<site-packages>/torch")
  endif()
  target_compile_definitions(puffer_adapter PRIVATE PUFFER_SHIM_TTP=1 _GLIBCXX_USE_CXX11_ABI=1)
  target_include_directories(puffer_adapter SYSTEM PRIVATE ${TORCH_DIR}/include ${TORCH_DIR}/include/torch/csrc/api/include)
  target_link_libraries(puffer_adapter PRIVATE ${TORCH_DIR}/lib/libtorch_cpu.so ${TORCH_DIR}/lib/libc10.so)
  set_target_properties(puffer_adapter PROPERTIES BUILD_RPATH "${TORCH_DIR}/lib" INSTALL_RPATH "${TORCH_DIR}/lib")
endif()
