/* 한국사 노트: 체크리스트 저장, 오른쪽 목차 */
(function () {
  'use strict';

  /* 체크 표시는 이 브라우저에만 저장한다 */
  document.querySelectorAll('.kh .checks').forEach(function (list) {
    var key = list.dataset.store;
    var saved = {};
    try {
      saved = JSON.parse(localStorage.getItem(key) || '{}') || {};
    } catch (e) {
      saved = {};
    }
    list.querySelectorAll('input[type=checkbox]').forEach(function (box) {
      box.checked = Boolean(saved[box.dataset.k]);
      box.addEventListener('change', function () {
        saved[box.dataset.k] = box.checked;
        try {
          localStorage.setItem(key, JSON.stringify(saved));
        } catch (e) {
          /* 저장이 막힌 브라우저에서는 표시만 바뀐다 */
        }
      });
    });
  });

  /* 넓은 화면에서만 오른쪽 목차를 켠다. 좁은 화면은 본문 위쪽 차례를 쓴다 */
  var wrapper = document.getElementById('toc-wrapper');
  var wide = window.matchMedia('(min-width: 1200px)');
  var started = false;

  function startToc() {
    if (started || !wide.matches || !wrapper || !window.tocbot) {
      return;
    }
    window.tocbot.init({
      tocSelector: '#toc',
      contentSelector: '.content',
      ignoreSelector: '[data-toc-skip]',
      headingSelector: 'h2, h3',
      orderedList: false,
      scrollSmooth: false,
      headingsOffset: 32
    });
    wrapper.classList.remove('invisible');
    started = true;
  }

  startToc();
  wide.addEventListener('change', startToc);
})();
