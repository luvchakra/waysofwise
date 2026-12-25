/* The saved branding (Admin -> Branding) for the server functions, kept 5 minutes per server instance. Never throws and never
   takes longer than 2 s: with no answer it gives the last known branding, or the starting one. */
const {merge} = require('../brand.js');
let B = null, AT = 0;
async function brand(){
  if (B && Date.now() - AT < 300000) return B;
  let t;
  try {
    const r = await Promise.race([require('./shared.js').rpc('branding'), new Promise((_, no) => { t = setTimeout(() => no(new Error('slow')), 2000); })]);
    B = merge(r.settings); AT = Date.now();
  } catch(e){} finally { clearTimeout(t); }
  return B || merge({});
}
module.exports = {brand};
