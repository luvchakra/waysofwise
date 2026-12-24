package com.waysofwise.tv;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.pm.PackageInfo;
import android.graphics.Bitmap;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.Gravity;
import android.view.KeyEvent;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.view.inputmethod.InputMethodManager;
import android.webkit.JavascriptInterface;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Button;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.TextView;

/**
 * The Android TV app: waysofwise.com full screen. The site sees "WaysOfWiseTV" in the browser name and switches to its
 * TV mode (tv.js, tv.css), which does all the arrow-key work. This class passes on what a web page can't get by itself:
 * the OK, Back and media buttons, the on-screen keyboard, keeping the screen on while a story plays, and a friendly
 * message when there is no internet. It opens nothing but the site itself.
 */
public class MainActivity extends Activity {
    private static final String HOME = "https://waysofwise.com/";
    private static final int OLDEST_WEBVIEW = 88;   // older ones can't draw the site

    private String home = HOME;
    private FrameLayout root;
    private WebView web;
    private View notice;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        if (BuildConfig.DEBUG && getIntent().getStringExtra("url") != null) home = getIntent().getStringExtra("url");
        root = new FrameLayout(this);
        setContentView(root);
        open();
    }

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    private void open() {
        root.removeAllViews();
        notice = null;
        if (webViewVersion() < OLDEST_WEBVIEW) {
            show(R.string.webview_title, R.string.webview_text);
            return;
        }
        web = new WebView(this);
        web.setBackgroundColor(0);   // the logo on the window behind shows until the first page is drawn
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        s.setUserAgentString(s.getUserAgentString() + " WaysOfWiseTV/" + BuildConfig.VERSION_NAME);
        WebView.setWebContentsDebuggingEnabled(BuildConfig.DEBUG);
        web.addJavascriptInterface(new Bridge(), "WOTWTV");
        web.setWebChromeClient(new WebChromeClient() {
            @Override public Bitmap getDefaultVideoPoster() { return Bitmap.createBitmap(1, 1, Bitmap.Config.ARGB_8888); }   // no grey play icon
        });
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return r.isForMainFrame() && !ours(r.getUrl()); }   // the robot check on the log-in page is a frame from Cloudflare
            @Override public void onPageStarted(WebView v, String url, Bitmap icon) { keepScreenOn(false); }
            @Override public void onReceivedError(WebView v, WebResourceRequest r, WebResourceError e) {
                if (!r.isForMainFrame()) return;
                root.post(() -> show(R.string.offline_title, R.string.offline_text));   // after this call: show() removes the web view
            }
            @Override public void onPageFinished(WebView v, String url) { v.setBackgroundColor(getColor(R.color.bg)); }
            @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {   // short of memory: start again instead of closing
                root.removeView(v);
                v.destroy();
                open();
                return true;
            }
        });
        root.addView(web, match());
        web.requestFocus();
        web.loadUrl(home);
    }

    /** Only the site itself opens in the app: no other website, no browser, no other app. */
    private boolean ours(Uri u) {
        Uri h = Uri.parse(home);
        return h.getScheme() != null && h.getScheme().equals(u.getScheme()) && h.getHost() != null && h.getHost().equals(u.getHost());
    }

    private int webViewVersion() {
        if (Build.VERSION.SDK_INT < 26) return OLDEST_WEBVIEW;   // can't ask there
        PackageInfo p = WebView.getCurrentWebViewPackage();
        if (p == null || p.versionName == null) return 0;
        try { return Integer.parseInt(p.versionName.split("\\.")[0]); } catch (NumberFormatException e) { return OLDEST_WEBVIEW; }
    }

    /* ---------- the remote ---------- */
    @Override
    public boolean dispatchKeyEvent(KeyEvent e) {
        if (notice != null || web == null) return super.dispatchKeyEvent(e);
        String media = media(e.getKeyCode());
        if (media != null) {
            if (e.getAction() == KeyEvent.ACTION_DOWN && e.getRepeatCount() == 0) web.evaluateJavascript("window.wotwRemote && wotwRemote('" + media + "')", null);
            return true;
        }
        switch (e.getKeyCode()) {
            case KeyEvent.KEYCODE_DPAD_CENTER:
            case KeyEvent.KEYCODE_NUMPAD_ENTER:
            case KeyEvent.KEYCODE_BUTTON_A:   // pages know OK as the Enter key
                return super.dispatchKeyEvent(new KeyEvent(e.getDownTime(), e.getEventTime(), e.getAction(), KeyEvent.KEYCODE_ENTER, e.getRepeatCount()));
            case KeyEvent.KEYCODE_BUTTON_B:
                if (e.getAction() == KeyEvent.ACTION_UP) onBackPressed();
                return true;
            default:
                return super.dispatchKeyEvent(e);
        }
    }

    private static String media(int code) {
        switch (code) {
            case KeyEvent.KEYCODE_MEDIA_PLAY_PAUSE:
            case KeyEvent.KEYCODE_HEADSETHOOK: return "playpause";
            case KeyEvent.KEYCODE_MEDIA_PLAY: return "play";
            case KeyEvent.KEYCODE_MEDIA_PAUSE:
            case KeyEvent.KEYCODE_MEDIA_STOP: return "pause";
            case KeyEvent.KEYCODE_MEDIA_NEXT:
            case KeyEvent.KEYCODE_CHANNEL_UP: return "next";
            case KeyEvent.KEYCODE_MEDIA_PREVIOUS:
            case KeyEvent.KEYCODE_CHANNEL_DOWN: return "prev";
            case KeyEvent.KEYCODE_MEDIA_FAST_FORWARD: return "forward";
            case KeyEvent.KEYCODE_MEDIA_REWIND: return "rewind";
            default: return null;
        }
    }

    /** The page answers Back first (close a menu, leave the player, go Home). When it has nowhere to go, the app closes. */
    @SuppressLint("GestureBackNavigation")
    @Override
    public void onBackPressed() {
        if (notice != null || web == null) { finish(); return; }
        web.evaluateJavascript("window.wotwBack ? wotwBack() : false", used -> { if (!"true".equals(used)) finish(); });
    }

    /* ---------- what the page may ask the app ---------- */
    private class Bridge {
        /** A story started or stopped: the TV must not start its screen saver over a playing story. */
        @JavascriptInterface public void playing(boolean on) { runOnUiThread(() -> keepScreenOn(on)); }
        /** OK was pressed on a text box. */
        @JavascriptInterface public void keyboard() {
            runOnUiThread(() -> {
                InputMethodManager m = (InputMethodManager) getSystemService(INPUT_METHOD_SERVICE);
                if (m != null && web != null) m.showSoftInput(web, 0);
            });
        }
    }

    private void keepScreenOn(boolean on) {
        if (on) getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    }

    /* ---------- leaving and coming back: the page pauses its story when it is hidden ---------- */
    @Override protected void onPause() { super.onPause(); if (web != null) web.onPause(); }
    @Override protected void onResume() { super.onResume(); if (web != null) web.onResume(); }
    @Override protected void onDestroy() {
        if (web != null) { root.removeView(web); web.destroy(); web = null; }
        super.onDestroy();
    }

    /* ---------- the message screen ---------- */
    private void show(int title, int text) {
        hideNotice();
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setGravity(Gravity.CENTER);
        box.setBackgroundColor(getColor(R.color.bg));
        box.setPadding(dp(48), dp(27), dp(48), dp(27));
        box.addView(line(title, 32), wrap(0));
        box.addView(line(text, 18), wrap(10));
        Button b = new Button(this);
        b.setText(R.string.retry);
        b.setAllCaps(false);
        b.setTextSize(20);
        b.setTextColor(getColor(R.color.on_accent));
        b.setBackgroundColor(getColor(R.color.accent));
        b.setPadding(dp(28), dp(10), dp(28), dp(10));
        b.setOnClickListener(v -> open());
        box.addView(b, wrap(24));
        if (web != null) { root.removeView(web); web.destroy(); web = null; }
        notice = box;
        root.addView(box, match());
        b.requestFocus();
    }

    private void hideNotice() { if (notice != null) { root.removeView(notice); notice = null; } }

    private TextView line(int text, int size) {
        TextView t = new TextView(this);
        t.setText(text);
        t.setTextSize(size);
        t.setGravity(Gravity.CENTER);
        t.setTextColor(getColor(R.color.ink));
        return t;
    }

    private int dp(int x) { return Math.round(x * getResources().getDisplayMetrics().density); }
    private static FrameLayout.LayoutParams match() { return new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT); }
    private LinearLayout.LayoutParams wrap(int top) {
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        p.topMargin = dp(top);
        return p;
    }
}
