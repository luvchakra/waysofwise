# Post to Instagram from The Ways of the Wise

Each episode in both feeds has a **Post to Instagram** button. It posts the Reel directly to Instagram through Instagram's official API, with no Buffer or other service in between. The Ways of Whisker goes to one account and The Way of Vedas goes to the other.

## How it works

The artifact page can't contact Instagram itself, because claude.ai blocks pages from calling other websites. So a small helper (`wotw_instagram.py`, about 300 lines of standard-library Python) runs on your computer. The Claude desktop app connects the page to it.

1. You press **Post now** on the page.
2. If the episode's video isn't on your computer yet, the page copies it into `~/WaysOfTheWise/videos/<series>/<episode id>.mp4`. This happens once per episode.
3. The helper uploads the file straight to Instagram using Meta's resumable upload. Because the file itself is uploaded, **no public link to the video is needed**.
4. Instagram processes the video, and the helper publishes the Reel with your caption. The page then shows a link to the Reel.

Your Instagram tokens are stored only in `~/.wotw-instagram/config.json` on your computer, and only you can read that file. They are never in the page. The helper renews each token automatically before its 60 days run out.

## One-time setup (about 20 minutes)

### 1. Make both Instagram accounts Professional
In the Instagram app, go to **Settings → Account type and tools → Switch to professional account**. Creator or Business both work, and you don't need a Facebook Page. Meta requires a professional account before the API can publish to it.

### 2. Create a Meta app (free)
1. Go to <https://developers.facebook.com/apps> and click **Create App**.
2. Choose **Other**, then **Business**. Give it a name, such as "Ways of the Wise poster".
3. Find the **Instagram** product and click **Set up**. This adds **API setup with Instagram login**.
4. Under **Generate access tokens**, click **Add account**. Log in to the **Whisker** Instagram account and allow access. Do the same for the **Vedas** account.
   - If Meta asks you to accept a tester invite, open Instagram, go to **Settings → Website permissions → Apps and websites → Tester invites**, and accept it.
5. Click **Generate token** next to each account and copy the token. It starts with `IG`.

Keep the app in **Development** mode. In that mode the app can post only to accounts that have a role on it, which here are your own two accounts, so it doesn't need App Review or business verification.

### 3. Install the helper
You need Python 3.8 or newer. It's already on most Macs; check with `python3 --version`.

1. Download these two files from the project Library (`instagram-helper/`) into one folder: `install.py` and `wotw_instagram.py`.
2. In Terminal, run `python3 install.py` from that folder.
   - It copies the helper to `~/WaysOfTheWise/`.
   - It adds the helper to the Claude desktop app as the local MCP server `wotw-instagram`, after backing up your config.
   - It asks for the tokens. Choose the series (`whisker` or `vedas`) and paste that account's token.
3. Quit the Claude desktop app completely and open it again.

### 4. Check it
Open The Ways of the Wise **in the Claude desktop app** and press the gear button at the top of either feed, then **Check connection**. You should see both accounts' usernames. The first time, choose **Allow** when Claude asks whether the page may use `wotw-instagram`.

## Using it
- Press the Instagram button on an episode. The caption from the Story Index, with its 5 hashtags, is already filled in, and you can edit it. Your edits are kept.
- Press **Post now** and then tap again to confirm.
- The first post of each episode takes longer while the video is copied to your computer.
- Instagram allows about 50 API posts per account per day.

## Command line (optional)
```
python3 ~/WaysOfTheWise/wotw_instagram.py status
python3 ~/WaysOfTheWise/wotw_instagram.py setup               # replace a token
python3 ~/WaysOfTheWise/wotw_instagram.py post vedas v03 caption.txt
```

## If something goes wrong
- **"Helper not reachable"**: The page must be open in the Claude desktop app, not a browser, and the app must have been restarted after you installed the helper.
- **"Invalid OAuth access token"**: Generate a new token in the Meta app and run `setup` again.
- **Video processing error**: Instagram accepts MP4 files up to 15 minutes long. All the episodes meet that.
