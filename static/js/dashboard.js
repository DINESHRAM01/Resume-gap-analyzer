/**
 * Enhanced Dashboard with Chart.js visualizations, KPI cards, tabs, and AI features.
 */
(function() {
  'use strict';
  
  var form = document.getElementById('analyzeForm');
  var loading = document.getElementById('loading');
  var errorEl = document.getElementById('error');
  var resultsSection = document.getElementById('resultsSection');
  var analyzeBtn = document.getElementById('analyzeBtn');
  var resumeFile = document.getElementById('resume_file');
  var jobFile = document.getElementById('job_file');
  var lastResult = null;
  var charts = { bar: null, pie: null, radar: null };

  // Theme toggle for dashboard
  var themeToggleDashboard = document.getElementById('themeToggleDashboard');
  if (themeToggleDashboard) {
    themeToggleDashboard.addEventListener('click', function() {
      var current = document.documentElement.getAttribute('data-theme');
      var next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem('theme', next);
      var icon = document.getElementById('themeIconDashboard');
      icon.className = next === 'dark' ? 'fas fa-moon' : 'fas fa-sun';
      updateChartsTheme();
    });
    var currentTheme = document.documentElement.getAttribute('data-theme');
    var icon = document.getElementById('themeIconDashboard');
    if (icon) icon.className = currentTheme === 'dark' ? 'fas fa-moon' : 'fas fa-sun';
  }

  function setLoading(on) {
    if (on) {
      loading.classList.remove('d-none');
      errorEl.classList.add('d-none');
      analyzeBtn.disabled = true;
      analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';
    } else {
      loading.classList.add('d-none');
      analyzeBtn.disabled = false;
      analyzeBtn.innerHTML = '<i class="fas fa-search me-2"></i>Analyze Resume';
    }
  }

  function setError(msg) {
    errorEl.textContent = msg;
    errorEl.classList.remove('d-none');
    resultsSection.classList.add('d-none');
  }

  function updateKPICards(data) {
    document.getElementById('kpiAts').textContent = (data.match_score || 0) + '%';
    document.getElementById('kpiResumeSkills').textContent = (data.resume_skills || []).length;
    document.getElementById('kpiMissingSkills').textContent = (data.missing_skills || []).length;
    var topRole = (data.recommended_roles || [])[0];
    if (topRole) {
      document.getElementById('kpiTopRole').textContent = topRole.title || '—';
      document.getElementById('kpiTopRoleScore').textContent = (topRole.readiness_score || topRole.score || 0) + '%';
    } else {
      document.getElementById('kpiTopRole').textContent = '—';
      document.getElementById('kpiTopRoleScore').textContent = '—';
    }
  }

  function updateATSProgress(score) {
    var bar = document.getElementById('atsProgressBar');
    if (bar) {
      bar.style.width = score + '%';
      bar.setAttribute('aria-valuenow', score);
      bar.textContent = score + '%';
      if (score >= 75) {
        bar.style.background = 'linear-gradient(135deg, #22C55E 0%, #10B981 100%)';
      } else if (score >= 50) {
        bar.style.background = 'linear-gradient(135deg, #F59E0B 0%, #F97316 100%)';
      } else {
        bar.style.background = 'linear-gradient(135deg, #EF4444 0%, #DC2626 100%)';
      }
    }
  }

  function updateOverview(data) {
    var summary = 'Your resume matches ' + (data.match_score || 0) + '% with the job description. ';
    if (data.strength_skills && data.strength_skills.length > 0) {
      summary += 'You have ' + data.strength_skills.length + ' matching skills. ';
    }
    if (data.missing_skills && data.missing_skills.length > 0) {
      summary += 'Consider adding ' + data.missing_skills.length + ' missing skills to improve your match.';
    }
    document.getElementById('overviewSummary').textContent = summary;
    updateATSProgress(data.match_score || 0);
  }

  function updateSkillGap(data) {
    var strengthDiv = document.getElementById('strengthSkills');
    strengthDiv.innerHTML = '';
    if ((data.strength_skills || []).length === 0) {
      strengthDiv.innerHTML = '<p class="text-muted mb-0">No matching skills found.</p>';
    } else {
      (data.strength_skills || []).forEach(function(s) {
        var chip = document.createElement('span');
        chip.className = 'skill-chip strength';
        chip.innerHTML = '<i class="fas fa-check-circle"></i>' + s;
        strengthDiv.appendChild(chip);
      });
    }
    
    var missingDiv = document.getElementById('missingSkills');
    missingDiv.innerHTML = '';
    if ((data.missing_skills || []).length === 0) {
      missingDiv.innerHTML = '<p class="text-muted mb-0">No missing skills. Great job!</p>';
    } else {
      (data.missing_skills || []).forEach(function(s) {
        var chip = document.createElement('span');
        chip.className = 'skill-chip missing';
        chip.innerHTML = '<i class="fas fa-exclamation-circle"></i>' + s;
        missingDiv.appendChild(chip);
      });
    }
  }

  function updateChartsTheme() {
    var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    var textColor = isDark ? '#e8e8ed' : '#1a1a24';
    var gridColor = isDark ? '#2a2a35' : '#e0e0e8';
    if (charts.bar) {
      charts.bar.options.scales.x.ticks.color = textColor;
      charts.bar.options.scales.y.ticks.color = textColor;
      charts.bar.options.scales.x.grid.color = gridColor;
      charts.bar.options.scales.y.grid.color = gridColor;
      charts.bar.update();
    }
    if (charts.pie) {
      charts.pie.options.plugins.legend.labels.color = textColor;
      charts.pie.update();
    }
    if (charts.radar) {
      charts.radar.options.scales.r.ticks.color = textColor;
      charts.radar.options.scales.r.grid.color = gridColor;
      charts.radar.options.plugins.legend.labels.color = textColor;
      charts.radar.update();
    }
  }

  function createBarChart(data) {
    var ctx = document.getElementById('chartBar');
    if (!ctx) return;
    var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    var textColor = isDark ? '#e8e8ed' : '#1a1a24';
    var gridColor = isDark ? '#2a2a35' : '#e0e0e8';
    if (charts.bar) charts.bar.destroy();
    charts.bar = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: ['Resume Skills', 'Job Skills'],
        datasets: [{
          label: 'Count',
          data: [(data.resume_skills || []).length, (data.job_skills || []).length],
          backgroundColor: ['#6366f1', '#22c55e'],
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { ticks: { color: textColor }, grid: { color: gridColor } },
          y: { ticks: { color: textColor }, grid: { color: gridColor }, beginAtZero: true }
        },
        plugins: { legend: { display: false } }
      }
    });
  }

  function createPieChart(data) {
    var ctx = document.getElementById('chartPie');
    if (!ctx) return;
    var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    var textColor = isDark ? '#e8e8ed' : '#1a1a24';
    var matched = (data.strength_skills || []).length;
    var missing = (data.missing_skills || []).length;
    if (charts.pie) charts.pie.destroy();
    charts.pie = new Chart(ctx, {
      type: 'pie',
      data: {
        labels: ['Matched Skills', 'Missing Skills'],
        datasets: [{
          data: [matched, missing],
          backgroundColor: ['#22c55e', '#eab308'],
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { labels: { color: textColor }, position: 'bottom' }
        }
      }
    });
  }

  function createRadarChart(data) {
    var ctx = document.getElementById('chartRadar');
    if (!ctx) return;
    var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    var textColor = isDark ? '#e8e8ed' : '#1a1a24';
    var gridColor = isDark ? '#2a2a35' : '#e0e0e8';
    var allSkills = [...new Set([...(data.resume_skills || []), ...(data.job_skills || [])])].slice(0, 8);
    var resumeSet = new Set((data.resume_skills || []).map(s => s.toLowerCase()));
    var jobSet = new Set((data.job_skills || []).map(s => s.toLowerCase()));
    var resumeData = allSkills.map(s => resumeSet.has(s.toLowerCase()) ? 1 : 0);
    var jobData = allSkills.map(s => jobSet.has(s.toLowerCase()) ? 1 : 0);
    if (charts.radar) charts.radar.destroy();
    charts.radar = new Chart(ctx, {
      type: 'radar',
      data: {
        labels: allSkills,
        datasets: [{
          label: 'Resume',
          data: resumeData,
          borderColor: '#6366f1',
          backgroundColor: 'rgba(99, 102, 241, 0.2)',
        }, {
          label: 'Job',
          data: jobData,
          borderColor: '#22c55e',
          backgroundColor: 'rgba(34, 197, 94, 0.2)',
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          r: {
            ticks: { color: textColor, stepSize: 1, max: 1 },
            grid: { color: gridColor }
          }
        },
        plugins: {
          legend: { labels: { color: textColor } }
        }
      }
    });
  }

  function updateRecommendations(data) {
    var rolesList = document.getElementById('rolesList');
    rolesList.innerHTML = '';
    (data.recommended_roles || []).forEach(function(r) {
      var col = document.createElement('div');
      col.className = 'col-md-4';
      var card = document.createElement('div');
      card.className = 'card h-100';
      card.innerHTML = '<div class="card-body"><h6 class="card-title">' + (r.title || '') + '</h6><p class="card-text small text-muted">Readiness: <strong>' + (r.readiness_score || r.score || 0) + '%</strong></p><p class="card-text small">Matched: ' + (r.match_count || 0) + ' / ' + (r.total_skills || 0) + ' skills</p></div>';
      col.appendChild(card);
      rolesList.appendChild(col);
    });
    var resList = document.getElementById('resourcesList');
    resList.innerHTML = '';
    (data.learning_resources || []).forEach(function(res) {
      var li = document.createElement('li');
      li.className = 'list-group-item';
      var a = document.createElement('a');
      a.href = res.url || '#';
      a.target = '_blank';
      a.rel = 'noopener';
      a.className = 'text-decoration-none';
      a.innerHTML = '<i class="fas fa-external-link-alt me-2"></i><strong>' + (res.skill || '') + ':</strong> ' + (res.title || res.url || '') + ' <span class="badge bg-secondary">' + (res.source || '') + '</span>';
      li.appendChild(a);
      resList.appendChild(li);
    });
  }

  function updateTips(data) {
    var accordion = document.getElementById('improvementTipsAccordion');
    accordion.innerHTML = '';
    var tips = data.improvement_tips || [];
    if (tips.length === 0) {
      accordion.innerHTML = '<p class="text-muted">No tips available.</p>';
    } else {
      tips.forEach(function(t, index) {
        var item = document.createElement('div');
        item.className = 'accordion-item';
        var itemId = 'tip' + index;
        var collapsed = index !== 0 ? 'collapsed' : '';
        var show = index === 0 ? 'show' : '';
        item.innerHTML = '<div class="accordion-header"><button class="' + collapsed + '" type="button" data-bs-toggle="collapse" data-bs-target="#' + itemId + '"><i class="fas fa-lightbulb me-2 text-warning"></i>' + (t.category || 'Tip') + '<i class="fas fa-chevron-down ms-auto"></i></button></div><div id="' + itemId + '" class="accordion-collapse collapse ' + show + '" data-bs-parent="#improvementTipsAccordion"><div class="accordion-body">' + (t.tip || '') + '</div></div>';
        accordion.appendChild(item);
      });
    }
    
    var kwTable = document.getElementById('keywordTableBody');
    kwTable.innerHTML = '';
    if ((data.keyword_suggestions || []).length === 0) {
      kwTable.innerHTML = '<tr><td colspan="3" class="text-muted text-center">No keyword suggestions.</td></tr>';
    } else {
      (data.keyword_suggestions || []).forEach(function(kw) {
        var tr = document.createElement('tr');
        tr.innerHTML = '<td><code class="px-2 py-1 rounded" style="background: var(--primary-light); color: var(--primary);">' + (kw.keyword || '') + '</code></td><td><span class="badge bg-secondary">' + (kw.suggest_section || '') + '</span></td><td class="small">' + (kw.reason || '') + '</td>';
        kwTable.appendChild(tr);
      });
    }
    
    var bulletsList = document.getElementById('resumeBulletsList');
    bulletsList.innerHTML = '';
    if ((data.resume_bullets || []).length === 0) {
      bulletsList.innerHTML = '<li class="list-group-item text-muted">No bullet suggestions available.</li>';
    } else {
      (data.resume_bullets || []).forEach(function(b) {
        var li = document.createElement('li');
        li.className = 'list-group-item';
        li.innerHTML = '<i class="fas fa-check-circle text-success me-2"></i><strong>' + (b.skill || '') + ':</strong> ' + (b.bullet || '');
        bulletsList.appendChild(li);
      });
    }
  }

  function showResults(data) {
    lastResult = data;
    updateKPICards(data);
    updateOverview(data);
    updateSkillGap(data);
    updateRecommendations(data);
    updateTips(data);
    createBarChart(data);
    createPieChart(data);
    createRadarChart(data);
    resultsSection.classList.remove('d-none');
    var navResults = document.getElementById('navResults');
    if (navResults) navResults.style.display = 'block';
    document.getElementById('resultsSection').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  form.addEventListener('submit', async function(e) {
    e.preventDefault();
    var resumeText = document.getElementById('resume_text').value.trim();
    var jobText = document.getElementById('job_text').value.trim();
    if (!resumeText && !resumeFile.files.length) {
      setError('Please paste resume text or upload a file.');
      return;
    }
    if (!jobText && !jobFile.files.length) {
      setError('Please paste job description or upload a file.');
      return;
    }
    setLoading(true);
    var formData = new FormData();
    formData.append('resume_text', resumeText);
    formData.append('job_text', jobText);
    if (resumeFile.files.length) formData.append('resume_file', resumeFile.files[0]);
    if (jobFile.files.length) formData.append('job_file', jobFile.files[0]);
    try {
      var r = await fetch('/analyze', {
        method: 'POST',
        body: formData
      });
      var json = await r.json();
      if (!r.ok) {
        setError(json.error || 'Analysis failed.');
        return;
      }
      showResults(json);
      errorEl.classList.add('d-none');
    } catch (err) {
      setError('Network error. Please try again.');
    } finally {
      setLoading(false);
    }
  });

  document.getElementById('downloadReportBtn').addEventListener('click', async function() {
    if (!lastResult) return;
    try {
      var r = await fetch('/report', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ result: lastResult })
      });
      if (!r.ok) throw new Error('Download failed');
      var blob = await r.blob();
      var a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'resume_analysis_report.pdf';
      a.click();
      URL.revokeObjectURL(a.href);
    } catch (err) {
      alert('Could not download report.');
    }
  });
})();
