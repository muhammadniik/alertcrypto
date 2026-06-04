/**
 * سیستم مدیریت خودکار حذف توست‌ها
 * پس از 3.5 ثانیه، توست با افکت محو و لغزش حذف می‌شود
 */

(function() {
  // مدت زمان نمایش هر توست (میلی‌ثانیه)
  const TOAST_DISPLAY_DURATION = 3500;
  // مدت زمان انیمیشن خروج (باید با transition در CSS هماهنگ باشد)
  const EXIT_ANIMATION_DURATION = 320; // معادل --transition-slow

  function removeToast(toast) {
    // اعمال کلاس یا استایل برای شروع انیمیشن خروج
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(-20px)';
    
    // پس از پایان انیمیشن، المان را حذف می‌کنیم
    setTimeout(() => {
      if (toast && toast.parentNode) {
        toast.remove();
      }
    }, EXIT_ANIMATION_DURATION);
  }

  function scheduleToastRemoval(toast) {
    setTimeout(() => {
      removeToast(toast);
    }, TOAST_DISPLAY_DURATION);
  }

  // اعمال روی توست‌هایی که هم‌اکنون در صفحه هستند
  document.querySelectorAll('.toast-message').forEach(toast => {
    scheduleToastRemoval(toast);
  });

  // نظارت بر توست‌هایی که بعداً به صفحه اضافه می‌شوند (مثلاً توسط جاوااسکریپت داینامیک)
  const observer = new MutationObserver((mutations) => {
    mutations.forEach((mutation) => {
      mutation.addedNodes.forEach((node) => {
        if (node.nodeType === 1 && node.matches && node.matches('.toast-message')) {
          scheduleToastRemoval(node);
        }
      });
    });
  });

  observer.observe(document.body, { childList: true, subtree: true });
})();