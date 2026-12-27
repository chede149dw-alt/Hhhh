#!/bin/bash
# Baixa do Modrinth as versões testadas. Não vão para o repositório.
mkdir -p "$(dirname "$0")/../gravador/baixados" && cd "$(dirname "$0")/../gravador/baixados" || exit 1
B=https://cdn.modrinth.com/data
curl -sSfL -o iris.jar "$B/YL57xq9U/versions/zsoi0dso/iris-fabric-1.8.8%2Bmc1.21.1.jar"
curl -sSfL -o sodium.jar "$B/AANobbMI/versions/26nVNc41/sodium-fabric-0.6.9%2Bmc1.21.1.jar"
curl -sSfL -o ComplementaryReimagined.zip "$B/HVnmMxH1/versions/fokAwHpM/ComplementaryReimagined_r5.10.1.zip"
unzip -q -o -j iris.jar 'META-INF/jars/*' -d libs
