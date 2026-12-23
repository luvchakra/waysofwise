# The Ways of the Wise for Android TV

One screen that opens https://waysofwise.com full screen. The site switches to its TV mode (`/tv.js`, `/tv.css`) when it sees
`WaysOfWiseTV` in the browser name. Changes to the site reach TVs at once; the app needs a new version only when something in
this folder changes. Rules: `docs/rules/site.md`, "TV mode and the Android TV app".

| What | How |
|---|---|
| Try TV mode on a computer | open `https://waysofwise.com/?tv=1`, use the arrow keys, Enter and Esc; `/?tv=0` turns it off |
| Check the pages | `node production/tools/tv_check.js --shots /tmp/tv` |
| Build | the **TV** workflow on GitHub; its `tv-app` artifact holds `app-debug.apk` (for trying on a TV) and `app-release.aab` (unsigned, for the Play Store) |
| Test on an emulator | the same workflow, `emulator_test.js` |
| Redraw the banner and icons | `node tv-app/make_art.js` |

## Before it can go on Google Play (needs Kunal)
1. A Google Play Console account.
2. An upload key to sign `app-release.aab`. Never put it in this repo.
3. The store page: `store/` has the icon and TV banner; screenshots come from the workflow. Also the content rating, data
   safety and target audience forms (children: Google's Families policy applies), and the Android TV form factor switched on.
4. A test login for Google's reviewers, because the stories need a sign-in.

The package name `com.waysofwise.tv` can never change after the first upload. Raise `versionCode` with every upload.
