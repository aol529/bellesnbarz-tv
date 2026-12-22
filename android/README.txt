Belle’s n’ Barz TV 1.0 Preview
The APK updates 0.8 and 0.9 Preview. It installs separately from 0.7. Export history before changing builds. Backup files contain history and targets only. Plans and drafts stay on the device.

Plan → Add an exercise. Search by name or category, choose a destination block and tap a result. Type a new name for a custom exercise. Edit sets and reps, reorder with arrows and move exercises between blocks. One, two, three or more exercises form straight sets, supersets, tri-sets or circuits. Rest only after each round is optional per day. Drafts survive reload on the same device. Save & restart commits them. The text editor still accepts the original four-column format. See guide.html for details.

Earlier notes follow.

Version 0.9 • Voice coaching
Train → Voice coaching → Enable voice → Test voice. Requires Sounds on this device and an installed local English voice. Choose set, timer and countdown announcements separately. Voice settings are local, outside backups. Keep the controller in the foreground. Speech is not routed to the stream or recordings. A nearby microphone may pick it up.


Belle’s n’ Barz TV | Android
The supplied 1.0 Preview installs separately from 0.7. Use History export and merge to copy history and goals. Templates and active sessions stay separate. To build the preview use PREVIEW=1 bash build.sh. Default builds keep the original package and require the original signing key to upgrade in place.

Install BellesnBarzTV.apk on Android 8 or newer with an up-to-date Android System WebView. It is a test build. There is no Internet permission. All assets are packaged inside the app. Camera and microphone access are optional and requested when used. Studio saves files via the Android document picker. Recording depends on WebView media support. Use short clips, keep the app foregrounded and save before exiting.

Train handles sets, rest and intervals. Plan edits the selected day. Studio controls local recording. Progress shows trends and targets. History imports or exports JSON. Export your history before uninstalling or switching builds. Android storage is separate from browser storage. To migrate from Pilot 4, export history in the original controller, then open History and merge that JSON here. This does not transfer workout templates, current sessions or videos.

The web edition handles second-screen and Wi-Fi control. The offline APK does not pair with a desktop. See the main README for web instructions.

Rebuild with a JDK, an Android SDK platform 35 or newer, build-tools and python3: run bash build.sh in this directory (ANDROID_HOME defaults to ~/Android/Sdk). Output is out/BellesnBarzTV.apk. The script generates a local test key if needed. Keep the same key for future updates. The distributed APK's private key is not included. A locally rebuilt package with a different key cannot update the distributed APK in place. Use your own release signing configuration before publication.
