/**
 * Theme Toggle - Modern SaaS Style
 * Syncs theme across all pages and updates icons
 */
(function() {
  'use strict';
  
  var stored = localStorage.getItem('theme');
  var prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  var theme = stored || (prefersDark ? 'dark' : 'light');
  
  // Set initial theme
  document.documentElement.setAttribute('data-theme', theme);
  
  // Update theme icon
  function updateThemeIcon(currentTheme) {
    var icons = document.querySelectorAll('.theme-icon, #themeIconDashboard');
    icons.forEach(function(icon) {
      if (icon) {
        icon.className = currentTheme === 'dark' ? 'fas fa-moon' : 'fas fa-sun';
      }
    });
  }
  
  // Theme toggle handler
  function toggleTheme() {
    var current = document.documentElement.getAttribute('data-theme');
    var next = current === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('theme', next);
    updateThemeIcon(next);
    
    // Trigger custom event for charts to update
    window.dispatchEvent(new CustomEvent('themechange', { detail: { theme: next } }));
  }
  
  // Header theme toggle
  var btn = document.getElementById('themeToggle');
  if (btn) {
    btn.addEventListener('click', toggleTheme);
    updateThemeIcon(theme);
  }
  
  // Dashboard theme toggle (handled in dashboard.js, but sync icon)
  updateThemeIcon(theme);
  
  // Listen for theme changes from dashboard
  window.addEventListener('themechange', function(e) {
    updateThemeIcon(e.detail.theme);
  });
})();
