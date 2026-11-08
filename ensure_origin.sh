#!/bin/sh
# Run after every container restart: the coordinator origin is sometimes reset to the ghost mirror.
git -C /home/user/fc-abr remote set-url origin https://github.com/lFalcoNl/fc-abr-ml.git
git -C /home/user/fc-abr remote get-url origin
