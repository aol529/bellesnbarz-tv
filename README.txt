Belle’s n’ Barz TV 1.0 Preview
The APK updates 0.8 and 0.9 Preview. It installs separately from 0.7. Export history before changing builds. Backup files contain history and targets only. Plans and drafts stay on the device.

Plan → Add an exercise. Search by name or category, choose a destination block and tap a result. Type a new name for a custom exercise. Edit sets and reps, reorder with arrows and move exercises between blocks. One, two, three or more exercises form straight sets, supersets, tri-sets or circuits. Rest only after each round is optional per day. Drafts survive reload on the same device. Save & restart commits them. The text editor still accepts the original four-column format. See guide.html for details.

Earlier notes follow.

Version 0.9 • Voice coaching
Train → Voice coaching → Enable voice → Test voice. Requires Sounds on this device and an installed local English voice. Choose set, timer and countdown announcements separately. Voice settings are local, outside backups. Keep the controller in the foreground. Speech is not routed to the stream or recordings. A nearby microphone may pick it up.


Belle’s n’ Barz TV

Version 0.8 • Studio → Screen shape changes the controller preview, local clips and Broadcast / Desktop graphics. Set OBS source and canvas to the displayed dimensions. Bar remains 1920 × 160. Close or stop recording before changing formats. The hosted version changes only after deployment.

Online: https://aol529.github.io/bellesnbarz-tv/ (or open index.html from this folder).

New here? Read the step-by-step guide: https://aol529.github.io/bellesnbarz-tv/guide.html (guide.html in this folder). It covers training, the plan, clocks and sounds, records and backups, a TV screen, the phone remote, the phone camera, going live on YouTube with OBS, recording clips, privacy and troubleshooting. The notes below are the detailed reference.

Open index.html in a desktop browser. Select a day and review Plan → Edit workout before starting. The six templates are examples based on your split. Adjust reps and sets, especially for unilateral exercises. Log total load in kg. Each block alternates through its exercises before the next block starts. Rest starts after every logged set except the last. Use zero for immediate transitions.

Click Broadcast, allow the popup and move it to a second screen. Double-click for fullscreen. Capture that window in OBS at 1920 x 1080. For built-in recording use the instructions below. Nothing is uploaded to YouTube. Keep the controller open. Reloading the controller may require reopening Broadcast.

For phone control on trusted private Wi-Fi, run python3 serve.py on the computer (Windows: py serve.py). Open the printed Phone URL on the phone and the Desktop URL on the computer, including #display. Use one controller. Keep the phone awake. If necessary use your computer’s Wi-Fi IP in the phone link. The display polls twice per second. HTTP is unencrypted and anyone with the link on the network can read and change the workout. Keep URLs out of recordings. Stop with Ctrl+C.

If the phone shows a blank page or can't connect: serve.py says "Phone connected" when it works. If no phone connects within 20 seconds it explains what to check for your system. Phone and computer must share the same Wi-Fi (not guest Wi-Fi or mobile data). Windows: allow Python on private networks when asked. macOS: allow incoming connections for Python. Linux with a firewall (ufw or firewalld): serve.py prints the command that opens the port to your home Wi-Fi only and offers to run it (it asks for your password); it closes the port again when you stop with Ctrl+C. To use another port: PORT=8800 python3 serve.py.

Phone remote: serve.py prints a QR code for the phone link; scan it with the phone camera and open it in Chrome. The links stay the same each time, so a phone bookmark and an OBS Browser Source keep working (the key is saved in your user settings folder, not in this folder). python3 serve.py --new-link makes new links if one was shown on stream or a phone was lost. Step-by-step setup through OBS and YouTube is in the app: Studio › Phone remote & OBS setup.

OBS: Sources › + › Browser, URL = the Desktop link, width 1920, height 1080.
Phone camera: cam.html (https://aol529.github.io/bellesnbarz-tv/cam.html) shows your phone's camera full frame. Add it in OBS as a Browser Source, 1920 × 1080, under the graphics or the bar. The first time it shows a QR code; scan it with the phone, open phone.html in Chrome or Safari and tap Share camera (rear or front, 720p or 1080p). After pairing only the camera shows, so the code never appears on stream. The video goes straight from phone to computer over WebRTC, encrypted; a small relay (shared with Fitball, see link.js) only introduces the two devices. Phone and computer usually need the same Wi-Fi; some strict networks block the direct link. cam.html#fit shows the whole picture instead of filling the frame, cam.html#pair shows a new QR code (the old phone link stops working).

Bar: a slim strip (exercise, next up, timer) for the top or bottom of the camera. Use the Bar link from serve.py as a Browser Source, width 1920, height 160. Without serve.py: Studio › Open bar, then Window Capture.

Getting the phone into OBS (OBS has no phone camera built in): iPhone + Mac, Continuity Camera (macOS 13+, iOS 16+) as a Video Capture Device. Android + Windows 11, Phone Link's connected camera (Android 9+), shows as a webcam. Any phone + any computer, the DroidCam OBS app + its OBS plugin (dev47apps.com), Wi-Fi or cable. Android by cable, scrcpy --video-source=camera --no-control (Android 12+, USB debugging), added with Window Capture.

Phone as the OBS camera: tap Studio › Close camera in this app first, or close the app. A phone lets only one app use its camera at a time, so the phone-camera feed in OBS stays black while this app holds it. The app now also closes its camera by itself when it goes to the background, unless a clip is recording.

Clock buttons (Train), like the BnB app: −10 s / +10 s give the rest less or more time, and move intervals or the session clock back or forward. ⏮ restarts the rest, or goes to the start of the interval phase (the one before if it just began); ⏭ skips the rest or goes to the next phase. Sounds on this device (a switch, on by default): 3-2-1 beeps, a halfway double beep on rests and phases of 20 s or more, a rest-over tone and buzz (not when you skip it), a high beep for work and a low one for recover. Sounds play on the controller only, never on the display or bar. The screen stays on during a workout.

Intervals: get ready, work, recover, rounds, sets, set rest and cool down, with presets Tabata, EMOM, 30/30, 40/20, Boxing 3×3 and Circuit. No recover straight before the finish or before a set rest.

Timer buttons (Train): Stop and Restart act on the clock that is running, intervals first, then rest, then the whole workout. Stop ends it (stopping the workout saves logged sets as a partial session); Restart starts it again from the beginning (restarting the workout saves logged sets as partial, then starts a new one). Reset workout saves logged sets as partial and goes back to Ready.

Session data and edited templates stay in the controller browser where storage is available. File and Wi-Fi sessions use separate storage. Completed sessions save automatically. Leaving a workout with logged sets saves a partial session. Intervals run separately from lifting sets. Exit intervals to return to lifting.

Broadcast studio
Open Studio for the live preview. Pick Lime, Amber, Ice or Rose. Last-set weight is hidden on screen by default. Studio › On stream adds: last session, best and goal under the exercise (on by default), and, off by default, a 7-second New best banner when a logged set beats your heaviest for that exercise (needs earlier history), and an end-of-workout summary card (time, sets, volume, new bests, change since the last workout of that day). The controller works these out from the private history and sends the display only those lines (s.ext); they also appear on the bar and in recorded clips. Show last load displays the previous logged set across exercises. The local sync service still receives the complete session. Rest shows the upcoming exercise in large type and the completed exercise below. The final screen totals exercises and logged reps. Use a modern browser with CSS container unit support. The Oswald typeface is embedded for offline use. Its licence is included.

Camera and local recording
1. Choose ONE recording window. For a desktop with a phone controller, use the Desktop localhost link printed by serve.py. Move the pointer or tap the display to reveal Studio at bottom right. For a single window, open Studio on the controller. Camera and audio stay on that device and in that window. They are never relayed. Camera access may be unavailable on ordinary HTTP phone links.
2. Select a camera direction before opening the camera. Grant access if prompted. Choose picture in picture, split screen or camera with a lower third. The preview uses a centre crop. Confirm framing before lifting. Close the camera to switch direction.
3. Choose Microphone before recording if you want sound. Record clip also works without a camera for graphics only. Clip controls are separate from workout controls. Pausing the recording leaves the workout timer running. Closing the studio panel does not stop the camera or recording.
4. Stop clip, then click Save clip. Save every clip before reloading or closing. Stop releases the microphone. Close camera separately. Clips stay in memory until the page closes. Record short segments and keep the recording window visible and awake. Test a short clip for playback, framing and sound first.
5. The recording contains a 1280 × 720 landscape, 720 × 1280 vertical or 1080 × 1080 square canvas at up to 25 fps with workout graphics and optional video. Controls are excluded. File format depends on the browser (WebM or MP4). For OBS window capture, collapse Studio and move the pointer away for three seconds. Keep bystanders out of frame unless they agree to recording.

Progress and records
Open Progress. Select an exercise and set your own target for a single set. Meeting or exceeding both numbers in one set counts as success. Zero kg makes this a reps-only goal. Targets never increase the load automatically. The controller shows the corresponding set from the last completed workout with that exercise, when available.

The 28-day totals count completed workouts only. Exercise records use the same name across days, ignoring case and extra spaces. Use separate names for different equipment or variations. The heaviest set uses reps to break ties. The bars compare up to eight completed sessions. Exercises without positive loads use reps. Volume is reps times entered kg, with no multiplier for sides or equipment and no estimate of body weight. Keep your load convention consistent. Timed intervals do not count as sets.

Workout history shows completed and partial sessions. Undoing the final set reopens the current workout and removes its completed entry until you finish again. History and goals stay in the controller browser and are excluded from the display sync payload. The ongoing set log is still synced.
Export history & targets downloads a private JSON backup. Save a backup before moving files or changing devices, URLs or browser profiles. Merge a backup adds missing sessions and targets without overwriting existing IDs or targets. It excludes the active unfinished workout, edited templates, and videos. The app cannot recover earlier workouts that were already cleared in previous versions.

Optional developer checks: run node tests/check.cjs from the extracted folder. These checks simulate the browser and media devices.
