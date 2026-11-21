#!/bin/sh
set -eu
cd "$(dirname "$0")"
sdk=${ANDROID_HOME:-"$HOME/Library/Android/sdk"}
tools="$sdk/build-tools/36.0.0"
platform="$sdk/platforms/android-37.0/android.jar"
export JAVA_HOME=${JAVA_HOME:-"/Applications/Android Studio.app/Contents/jbr/Contents/Home"}
export PATH="$JAVA_HOME/bin:$PATH"

out="$PWD/.build"
mkdir -p "$out/assets"
classes=$(mktemp -d "$out/classes.XXXXXX")
trap 'rm -rf "$classes"' EXIT
cp ../../libraries/example/assets/fonts/Inter-Regular.ttf "$out/assets/"
"$tools/aapt" package -f -M AndroidManifest.xml -I "$platform" -A "$out/assets" -F "$out/unsigned.apk"
javac --release 17 -classpath "$platform" -d "$classes" cases/example/autocomplete/MainActivity.java
jar --create --file "$out/classes.jar" -C "$classes" .
"$tools/d8" --lib "$platform" --min-api 26 --output "$out" "$out/classes.jar"
zip -q -j "$out/unsigned.apk" "$out/classes.dex"
"$tools/zipalign" -f 4 "$out/unsigned.apk" "$out/aligned.apk"
if [ ! -f "$out/debug.keystore" ]; then
  keytool -genkeypair -keystore "$out/debug.keystore" -storepass android -keypass android \
    -alias androiddebugkey -keyalg RSA -keysize 2048 -validity 3650 -dname 'CN=Local Debug'
fi
"$tools/apksigner" sign --ks "$out/debug.keystore" --ks-pass pass:android \
  --out "$out/test-host.apk" "$out/aligned.apk"
