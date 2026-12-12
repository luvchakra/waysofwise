/* Site settings for The Ways of the Wise.
   VIDEO_API:  '/api/video' (the Vercel function in api/video.js). For each episode it checks the paywall
               flags set on admin.html and answers {"url": "<short-lived link>", "ttl": 600}, or 402 when
               that episode's video or audio is for members. The page never sees a permanent video URL.
   VIDEO_BASE: used only when VIDEO_API is '' (e.g. a plain static host): a public folder URL (ending in /)
               holding ep01.mp4, ep02.mp4 ... (the "video" names in episodes.json). */
window.WOTW = {
  VIDEO_API: '/api/video',
  VIDEO_BASE: ''
};
