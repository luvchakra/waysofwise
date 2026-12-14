/* GET /api/hls: adaptive-streaming playlists with signed links to the pieces. See lib/hls.js. */
module.exports = require('../lib/hls.js').handler;
