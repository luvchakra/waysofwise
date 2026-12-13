/* Site settings for The Ways of the Wise.
   VIDEO_API:  '/api/video' (the Vercel function in api/video.js). For each episode it checks the paywall
               flags set on admin.html and answers {"url": "<short-lived link>", "ttl": 600}, or 402 when
               that episode's video or audio is for members. The page never sees a permanent video URL.
   VIDEO_BASE: used only when VIDEO_API is '' (e.g. a plain static host): a public folder URL (ending in /)
               holding ep01.mp4, ep02.mp4 ... (the "video" names in episodes.json).
   SUPABASE_URL / SUPABASE_KEY: the Supabase project used for sign-in and memberships. The key is the
               public "publishable" key; it is safe in the page (row-level security protects the data). */
window.WOTW = {
  VIDEO_API: '/api/video',
  VIDEO_BASE: '',
  VEDAS_ON_SITE: true, // true once the Vedas videos are uploaded to R2 (vedas/<id>.mp4, e.g. vedas/v01.mp4, vedas/s2e01.mp4)
  SCIENCE_ON_SITE: true, // true once the Science videos are uploaded to R2 (science/<id>.mp4, e.g. science/wos01.mp4)
  SUPABASE_URL: 'https://uunbndrocnohsicgiqdm.supabase.co',
  SUPABASE_KEY: 'sb_publishable_nd3-B_p48ErIHqVgA9-D6w_Al_xJkoi'
};
