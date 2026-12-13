/* Site settings for The Ways of the Wise.
   VIDEO_BASE: public folder URL (ending in /) holding ep01.mp4, ep02.mp4 ... (the "video" names in episodes.json).
   VIDEO_API:  leave '' for now. When the paywall arrives, set it to an endpoint such as '/api/video'
               that checks the viewer and answers {"url": "<short-lived signed link>", "ttl": 300},
               or 401/402 when they may not watch. The page then never sees a permanent video URL. */
window.WOTW = {
  VIDEO_BASE: 'https://github.com/luvchakra/waysofwise/releases/download/whisker-videos/',
  VIDEO_API: ''
};
