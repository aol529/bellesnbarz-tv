#!/bin/bash
# Builds out/BellesnBarzTV.apk from ../index.html with the plain SDK tools (no Gradle).
set -eu
cd "$(dirname "$0")"
sdk="${ANDROID_HOME:-$HOME/Android/Sdk}"
bt="${BUILD_TOOLS:-$(ls -d "$sdk"/build-tools/* | sort -V | tail -1)}"
jar="${ANDROID_JAR:-$(ls -d "$sdk"/platforms/android-3[5-9]*/android.jar | sort -V | head -1)}"
rm -rf out/classes out/dex out/assets; mkdir -p out/classes out/dex out/assets
cp ../index.html out/assets/index.html
"$bt/aapt2" compile --dir res -o out/res.zip
manifest=AndroidManifest.xml
if [ "${PREVIEW:-0}" = 1 ]; then
 manifest=out/AndroidManifest.xml
 sed -e 's/package="io.github.aol529.bellesnbarztv"/package="io.github.aol529.bellesnbarztv.preview"/' -e 's/name=".MainActivity"/name="io.github.aol529.bellesnbarztv.MainActivity"/' -e 's/Barz TV"/Barz TV 1.0 Preview"/' AndroidManifest.xml > "$manifest"
fi
"$bt/aapt2" link -I "$jar" --manifest "$manifest" -A out/assets -o out/base.apk out/res.zip
javac -source 8 -target 8 -classpath "$jar" -d out/classes $(find src -name '*.java')
"$bt/d8" --lib "$jar" --min-api 26 --output out/dex $(find out/classes -name '*.class')
python3 -I -c "import shutil,zipfile; shutil.copy('out/base.apk','out/app.apk'); zipfile.ZipFile('out/app.apk','a').write('out/dex/classes.dex','classes.dex')"
"$bt/zipalign" -f 4 out/app.apk out/aligned.apk
# Test key only, kept out of git (see .gitignore). Use a real release key before publishing.
if [ ! -f out/test.jks ]; then
 keytool -genkeypair -keystore out/test.jks -storepass android -keypass android -alias test -keyalg RSA -keysize 2048 -validity 3650 -dname "CN=BellesnBarz TV test"
fi
"$bt/apksigner" sign --ks out/test.jks --ks-pass pass:android --out out/BellesnBarzTV.apk out/aligned.apk
"$bt/apksigner" verify out/BellesnBarzTV.apk && echo "Built android/out/BellesnBarzTV.apk"
