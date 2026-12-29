# The Ways of the Wise for Android TV

One screen that opens https://waysofwise.com full screen. The site switches to its TV mode (`/tv.js`, `/tv.css`) when it sees
`WaysOfWiseTV` in the browser name. Changes to the site reach TVs at once; the app needs a new version only when something in
this folder changes. Rules: `docs/rules/site.md`, "TV mode and the Android TV app".

| What | How |
|---|---|
| Try TV mode on a computer | open `https://waysofwise.com/?tv=1`, use the arrow keys, Enter and Esc; `/?tv=0` turns it off |
| Check the pages | `node production/tools/tv_check.js --shots /tmp/tv` |
| Build | the **TV app** workflow on GitHub; its `tv-app` artifact holds `app-debug.apk` (for trying on a TV) and `app-release.aab` (unsigned, for the Play Store) |
| Test on an emulator | the same workflow, `emulator_test.js` |
| Redraw the banner and icons | `node tv-app/make_art.js` |

## Google Play (the founder said yes, 2026-12-23)
- **Signing**: `tv-app/sign.sh app-release.aab out.aab KEY_DIR` signs the workflow's bundle with the upload key. The key is not in this
  repo and must never be: it lives in the project's files, `tv-app/signing/`, and the founder keeps a copy. Google holds the real app key
  (Play App Signing), so a lost upload key can be reset in Play Console.
- **Store page**: words and form answers in `store/listing.md`; pictures in `store/` (`make_art.js`) and TV screenshots from
  `store_shots.js`.
- **Children's policy risk**: Google's Families policy says an app for children must not "merely provide a webview of a website"
  without the website owner's permission. We own the site, but a reviewer may still refuse; the answer then is native screens and player.
- Reviewers need a test login, because the stories need a sign-in. Never write it in this repo.

The package name `com.waysofwise.tv` can never change after the first upload. Raise `versionCode` with every upload.
