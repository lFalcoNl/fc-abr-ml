/* Stand-in for Puffer's autoconf config.h (I/O-only shim, owner Q12 default).
 * Puffer's configure.ac probes <experimental/filesystem>; with g++ >= 9 the C++17 <filesystem> is the same API,
 * so the vendored filesystem.hh is pointed at it. Only fs::path, operator/ and fs::exists are used (puffer_ttp.cc). */
#ifndef PUFFER_SHIM_CONFIG_H
#define PUFFER_SHIM_CONFIG_H
#define HAVE_FILESYSTEM 1
#endif
