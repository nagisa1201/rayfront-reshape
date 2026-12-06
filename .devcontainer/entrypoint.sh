
#!/usr/bin/env bash
set -eo pipefail

cd /workspace/RayFronts

source /opt/ros/humble/setup.bash

echo "=================================="
echo "       RayFronts Dev Container"
echo "=================================="

if ! compgen -G "rayfronts/csrc/build/rayfronts_cpp*.so" > /dev/null; then
    echo "[RayFronts] Building local C++ extension..."
    CMAKE_INSTALL_PREFIX=/usr/local ./compile.sh
else
    echo "[RayFronts] C++ extension already exists."
fi

echo "[RayFronts] Container is ready."

exec sleep infinity
