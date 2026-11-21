#!/bin/sh
set -eu
cd "$(dirname "$0")"
export DEVELOPER_DIR=${DEVELOPER_DIR:-/Applications/Xcode.app/Contents/Developer}
app="$PWD/.build/ContractTestHost.app"
mkdir -p "$app"
cp ../../libraries/example/assets/fonts/Inter-Regular.ttf "$app/"
xcrun --sdk iphonesimulator swiftc -parse-as-library \
  -sdk "$(xcrun --sdk iphonesimulator --show-sdk-path)" \
  -target arm64-apple-ios17.0-simulator cases/example/autocomplete/AutocompleteProof.swift -o "$app/ContractTestHost"
/usr/bin/plutil -convert xml1 -o "$app/Info.plist" - <<'PLIST'
{
  CFBundleDisplayName = "UI Contracts Test Host";
  CFBundleExecutable = ContractTestHost;
  CFBundleIdentifier = "org.uicontracts.testhost";
  CFBundleInfoDictionaryVersion = "6.0";
  CFBundlePackageType = APPL;
  CFBundleShortVersionString = "1.0";
  CFBundleVersion = 1;
  CFBundleSupportedPlatforms = (iPhoneSimulator);
  MinimumOSVersion = "17.0";
  UIDeviceFamily = (1);
  UIAppFonts = ("Inter-Regular.ttf");
  UILaunchScreen = {};
}
PLIST
codesign --force --sign - "$app"
