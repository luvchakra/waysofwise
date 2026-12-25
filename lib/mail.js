/* Sends email through SMTP (GoDaddy Workspace / Microsoft 365 mailbox), the same way WonderHome does.
   Nothing is sent until these are set in Vercel -> Project -> Settings -> Environment Variables
   (never in the repository):
     SMTP_HOST      smtpout.secureserver.net (GoDaddy)
     SMTP_PORT      465 (SSL, the default) or 587 (STARTTLS)
     SMTP_USER      the mailbox, e.g. hello@yourdomain.com
     SMTP_PASSWORD  the mailbox password (mark it Sensitive)
     SMTP_FROM      optional display sender, e.g. "The Ways of the Wise <hello@yourdomain.com>" (defaults to SMTP_USER)
   Failures come back as a short plain reason, never the server's raw reply or the password. */
let T = null;
const ready = () => !!(process.env.SMTP_HOST && process.env.SMTP_USER && process.env.SMTP_PASSWORD);

function transport(){
  if (T) return T;
  const nodemailer = require('nodemailer'), E = process.env, port = +E.SMTP_PORT || 465;
  T = nodemailer.createTransport({
    host: E.SMTP_HOST, port, secure: port === 465, requireTLS: port !== 465,
    auth: {user: E.SMTP_USER, pass: E.SMTP_PASSWORD},
    connectionTimeout: 10000, greetingTimeout: 10000, socketTimeout: 15000,
    disableFileAccess: true, disableUrlAccess: true
  });
  return T;
}

async function send({to, name, subject, html, text}){
  if (!ready()) throw new Error('email is not set up yet');
  const from = process.env.SMTP_FROM || {name: name || 'The Ways of the Wise', address: process.env.SMTP_USER};
  try { await transport().sendMail({from, to, subject, html, text}); }
  catch(e){
    T = null;
    const c = e && (e.code || '');
    throw new Error(c === 'EAUTH' ? 'the email login was refused, check SMTP_USER and SMTP_PASSWORD'
      : c === 'ETIMEDOUT' || c === 'ECONNECTION' || c === 'ESOCKET' ? 'could not reach the email server'
      : c === 'EENVELOPE' ? 'the email server refused that address' : 'the email server did not accept the message');
  }
}

module.exports = {send, ready};
