/* Small UI translations for the sphinx-material theme. */
(function () {
  function run() {
    document.querySelectorAll(".md-skip").forEach(function (el) {
      el.textContent = " 跳到正文 ";
    });
    document.querySelectorAll(".md-search-result__meta").forEach(function (el) {
      el.textContent = "输入以开始搜索";
    });
    document.querySelectorAll("a.md-source").forEach(function (el) {
      el.setAttribute("title", "查看源码仓库");
    });
    document.querySelectorAll(".md-footer-copyright").forEach(function (el) {
      var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      var node;
      while ((node = walker.nextNode())) {
        if (!node.nodeValue) continue;
        node.nodeValue = node.nodeValue
          .replace(/Created using\s*/, "使用 ")
          .replace(/\s+and\s+/g, " 和 ");
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else {
    run();
  }
})();
