// X (Twitter) conversion pixel (base ID rlxx7) gated behind explicit cookie consent.
// Loaded as an external file because the CSP forbids inline scripts.
// Nothing from X loads until the visitor clicks Accept (aw_ads_consent === 'yes'),
// and the pixel only runs on the production domain (agentworkshq.com).
(function () {
  var CONSENT_KEY = 'aw_ads_consent';
  var PROD_HOST = 'agentworkshq.com';
  // Set by the owner after creating the 'Download' event in X Events Manager.
  var X_DOWNLOAD_EVENT_ID = '';
  var pixelLoaded = false;

  function getConsent() {
    try {
      return window.localStorage.getItem(CONSENT_KEY);
    } catch (err) {
      return null;
    }
  }

  function setConsent(value) {
    try {
      window.localStorage.setItem(CONSENT_KEY, value);
    } catch (err) {
      // Ignore storage errors in restricted browsing modes.
    }
  }

  function loadXPixel() {
    if (pixelLoaded) return;
    if (window.location.hostname !== PROD_HOST) return;
    if (getConsent() !== 'yes') return;
    pixelLoaded = true;
    !function(e,t,n,s,u,a){e.twq||(s=e.twq=function(){s.exe?s.exe.apply(s,arguments):s.queue.push(arguments);},s.version='1.1',s.queue=[],u=t.createElement(n),u.async=!0,u.src='https://static.ads-twitter.com/uwt.js',a=t.getElementsByTagName(n)[0],a.parentNode.insertBefore(u,a))}(window,document,'script');
    window.twq('config', 'rlxx7');
  }

  function trackDownloadEvent() {
    if (!X_DOWNLOAD_EVENT_ID) return;
    if (window.location.hostname !== PROD_HOST) return;
    if (getConsent() !== 'yes') return;
    if (typeof window.twq === 'function') {
      window.twq('event', X_DOWNLOAD_EVENT_ID, {});
    }
  }

  function initConsentBanner() {
    var banner = document.querySelector('[data-aw-consent]');
    var choice = getConsent();

    if (choice === 'yes') {
      if (banner) banner.hidden = true;
      loadXPixel();
    } else if (choice === 'no') {
      if (banner) banner.hidden = true;
    } else if (banner) {
      banner.hidden = false;
    }

    if (banner) {
      var acceptBtn = banner.querySelector('[data-aw-consent-choice="yes"]');
      var declineBtn = banner.querySelector('[data-aw-consent-choice="no"]');
      if (acceptBtn) {
        acceptBtn.addEventListener('click', function () {
          setConsent('yes');
          banner.hidden = true;
          loadXPixel();
        });
      }
      if (declineBtn) {
        declineBtn.addEventListener('click', function () {
          setConsent('no');
          banner.hidden = true;
        });
      }
    }

    var reopenButtons = document.querySelectorAll('[data-aw-cookie-settings]');
    for (var i = 0; i < reopenButtons.length; i++) {
      reopenButtons[i].addEventListener('click', function () {
        if (!banner) return;
        banner.hidden = false;
        var firstBtn = banner.querySelector('button');
        if (firstBtn) firstBtn.focus();
      });
    }
  }

  function initDownloadEvents() {
    var path = window.location.pathname.replace(/\/+$/, '');
    if (path !== '/download') return;

    var copyBtn = document.querySelector('[data-copy="install-cmd"]');
    if (copyBtn) {
      copyBtn.addEventListener('click', trackDownloadEvent);
    }

    var installLinks = document.querySelectorAll('a[href*="install.sh"]');
    for (var i = 0; i < installLinks.length; i++) {
      installLinks[i].addEventListener('click', trackDownloadEvent);
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () {
      initConsentBanner();
      initDownloadEvents();
    });
  } else {
    initConsentBanner();
    initDownloadEvents();
  }
})();
