/* GAMs in Python: interactive course runtime.
 * Runs exercise code in the browser with Pyodide (https://pyodide.org). */
(function () {
  'use strict';

  var PYODIDE_VERSION = '0.29.5';
  var ROOT = new URL('../', document.currentScript.src).href;
  var INDEX_URL = window.PYODIDE_INDEX_URL || ('https://cdn.jsdelivr.net/pyodide/v' + PYODIDE_VERSION + '/full/');
  var WHEELS = ['python_utils-4.2.2-py3-none-any.whl', 'progressbar2-4.7.1-py3-none-any.whl', 'pygam-0.12.0-py3-none-any.whl'];
  var DATA = ['mcycle.csv', 'mpg.csv', 'meuse.csv', 'csale.csv', 'new_credit_data.csv', 'pollution.csv'];
  var STORE = 'gams-in-python:completed';

  /* ------------------------------------------------------------ progress */
  function loadDone() {
    try { return new Set(JSON.parse(localStorage.getItem(STORE) || '[]')); } catch (e) { return new Set(); }
  }
  function saveDone(s) {
    try { localStorage.setItem(STORE, JSON.stringify(Array.from(s))); } catch (e) { /* storage unavailable */ }
  }
  var done = loadDone();

  /* ------------------------------------------------------------ python */
  var BOOT_PY = [
    'import sys, io, ast, os, json, base64, warnings, traceback',
    'from contextlib import redirect_stdout, redirect_stderr',
    'os.chdir("/home/pyodide"); sys.path.insert(0, "/home/pyodide")',
    'import matplotlib; matplotlib.use("Agg")',
    'import matplotlib.pyplot as plt',
    'plt.rcParams.update({"figure.dpi": 100, "figure.figsize": (6.4, 4.2), "axes.spines.top": False, "axes.spines.right": False})',
    'warnings.filterwarnings("ignore", message=".*KNOWN BUG.*")',
    'warnings.filterwarnings("ignore", category=DeprecationWarning)',
    'warnings.filterwarnings("ignore", category=FutureWarning)',
    'import numpy as np, pandas as pd',
    'pd.set_option("display.width", 90); pd.set_option("display.max_columns", 10)',
    'np.set_printoptions(precision=4, suppress=True, linewidth=90)',
    'import pygam, gamtools',
    '',
    'def _is_mpl(v):',
    '    if isinstance(v, (list, tuple)) and v: v = v[0]',
    '    return type(v).__module__.startswith(("matplotlib", "mpl_toolkits"))',
    '',
    'def _exec_cell(code, ns):',
    '    tree = ast.parse(code, "<exercise>", "exec")',
    '    last = None',
    '    if tree.body and isinstance(tree.body[-1], ast.Expr):',
    '        last = ast.Expression(tree.body.pop().value)',
    '    exec(compile(tree, "<exercise>", "exec"), ns)',
    '    if last is not None:',
    '        v = eval(compile(last, "<exercise>", "eval"), ns)',
    '        if v is not None and not _is_mpl(v):',
    '            print(repr(v))',
    '',
    'def _fmt_error(e, code):',
    '    tb = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == "<exercise>"]',
    '    line = tb[-1].lineno if tb else getattr(e, "lineno", None)',
    '    msg = "%s: %s" % (type(e).__name__, e)',
    '    if line: msg = "Line %d\\n%s" % (line, msg)',
    '    if "___" in str(e) or "___" in code and isinstance(e, (NameError, SyntaxError)):',
    '        msg += "\\n\\nHint: replace every ___ blank with your own code before running."',
    '    return msg',
    '',
    'class _Fail(Exception): pass',
    'def _check(cond, msg):',
    '    if not cond: raise _Fail(msg)',
    '',
    'def _run(code, setup, test):',
    '    plt.close("all")',
    '    ns = {"__name__": "__main__"}',
    '    out, err = io.StringIO(), io.StringIO()',
    '    ok = True',
    '    with redirect_stdout(out), redirect_stderr(err):',
    '        try:',
    '            if setup: exec(setup, ns)',
    '            _exec_cell(code, ns)',
    '        except Exception as e:',
    '            ok = False',
    '            err.write(_fmt_error(e, code))',
    '    figs = []',
    '    for n in plt.get_fignums():',
    '        b = io.BytesIO(); plt.figure(n).savefig(b, format="png", bbox_inches="tight", dpi=100)',
    '        figs.append(base64.b64encode(b.getvalue()).decode())',
    '    plt.close("all")',
    '    res = {"out": out.getvalue(), "err": err.getvalue(), "figs": figs, "ok": ok}',
    '    if test:',
    '        if not ok:',
    '            res["passed"] = False; res["msg"] = "Your code raised an error. Fix it, then submit again."',
    '        else:',
    '            ns.update({"check": _check, "__code__": code})',
    '            try:',
    '                with redirect_stdout(io.StringIO()):',
    '                    exec(test, ns)',
    '                res["passed"] = True; res["msg"] = ns.get("__success__", "Well done!")',
    '            except _Fail as e:',
    '                res["passed"] = False; res["msg"] = str(e)',
    '            except Exception as e:',
    '                res["passed"] = False; res["msg"] = "Something is not quite right yet (%s: %s)." % (type(e).__name__, e)',
    '    return json.dumps(res)'
  ].join('\n');

  var pyPromise = null;
  function loadScript(src) {
    return new Promise(function (res, rej) {
      var s = document.createElement('script');
      s.src = src; s.onload = res;
      s.onerror = function () { rej(new Error('Could not load ' + src)); };
      document.head.appendChild(s);
    });
  }
  async function fetchBytes(url) {
    var r = await fetch(url);
    if (!r.ok) throw new Error('Could not download ' + url);
    return new Uint8Array(await r.arrayBuffer());
  }
  function getPython(status) {
    if (!pyPromise) {
      pyPromise = (async function () {
        status('Starting Python in your browser (about 20 seconds the first time)');
        if (!window.loadPyodide) await loadScript(INDEX_URL + 'pyodide.js');
        var py = await window.loadPyodide({ indexURL: INDEX_URL });
        status('Loading numpy, scipy, pandas and matplotlib');
        await py.loadPackage(['numpy', 'scipy', 'pandas', 'matplotlib', 'typing-extensions', 'micropip']);
        status('Installing pyGAM');
        py.globals.set('_wheels', py.toPy(WHEELS.map(function (w) { return new URL('assets/wheels/' + w, ROOT).href; })));
        await py.runPythonAsync('import micropip\nawait micropip.install(list(_wheels), deps=False)');
        status('Loading course data');
        py.FS.mkdirTree('/home/pyodide/data');
        var files = await Promise.all(DATA.map(function (f) { return fetchBytes(new URL('assets/data/' + f, ROOT).href); }));
        DATA.forEach(function (f, i) { py.FS.writeFile('/home/pyodide/data/' + f, files[i]); });
        py.FS.writeFile('/home/pyodide/gamtools.py', await fetchBytes(new URL('assets/gamtools.py', ROOT).href));
        await py.runPythonAsync(BOOT_PY);
        return py;
      })();
      pyPromise.catch(function () { pyPromise = null; });
    }
    return pyPromise;
  }

  // Runs are queued so two cells never execute at the same time.
  var queue = Promise.resolve();
  function runPython(code, setup, test, status) {
    var job = queue.then(async function () {
      var py = await getPython(status);
      status('Running');
      await new Promise(function (r) { setTimeout(r, 30); });
      var fn = py.globals.get('_run');
      try { return JSON.parse(fn(code, setup || '', test || '')); } finally { fn.destroy(); }
    });
    queue = job.catch(function () {});
    return job;
  }

  /* ------------------------------------------------------------ code blocks */
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function scriptText(root, cls) {
    var s = root.querySelector('script.' + cls);
    return s ? s.textContent.replace(/<\\\/script/g, '</script') : '';
  }

  function initCodeBlock(block) {
    if (block._ready) { if (block._cm) block._cm.refresh(); return; }
    block._ready = true;
    var src = scriptText(block, 'src');
    var solution = scriptText(block, 'solution');
    var test = scriptText(block, 'test');
    var setup = scriptText(block, 'setup');
    var ta = block.querySelector('textarea');
    ta.value = src;
    var cm = null;
    if (window.CodeMirror) {
      cm = window.CodeMirror.fromTextArea(ta, {
        mode: 'python', lineNumbers: false, indentUnit: 4, viewportMargin: Infinity, lineWrapping: true,
        extraKeys: {
          'Shift-Enter': function () { run(false); },
          'Tab': function (c) { c.replaceSelection('    '); }
        }
      });
      block._cm = cm;
    } else {
      ta.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.shiftKey) { e.preventDefault(); run(false); } });
    }
    function getCode() { return cm ? cm.getValue() : ta.value; }
    function setCode(v) { if (cm) cm.setValue(v); else ta.value = v; }

    var output = block.querySelector('.output');
    var inner = block.querySelector('.output-inner');
    var buttons = block.querySelectorAll('.actions .btn');
    var runBtn = block.querySelector('.run');
    var submitBtn = block.querySelector('.submit');

    function status(msg) {
      inner.textContent = '';
      inner.appendChild(el('div', 'status', msg));
    }
    async function run(withTest) {
      output.hidden = false;
      buttons.forEach(function (b) { b.disabled = true; });
      status('Waiting for Python');
      try {
        var r = await runPython(getCode(), setup, withTest ? test : '', status);
        inner.textContent = '';
        if (r.out) inner.appendChild(el('pre', null, r.out));
        if (r.err) inner.appendChild(el('pre', 'stderr', r.err));
        r.figs.forEach(function (b64, i) {
          var img = el('img');
          img.src = 'data:image/png;base64,' + b64;
          img.alt = 'Plot ' + (i + 1) + ' produced by the code';
          inner.appendChild(img);
        });
        if (!r.out && !r.err && !r.figs.length) inner.appendChild(el('pre', null, 'Code ran without printing anything.'));
        if (withTest) {
          var fb = el('div', 'feedback ' + (r.passed ? 'pass' : 'fail'), (r.passed ? '✓ ' : '✗ ') + r.msg);
          inner.appendChild(fb);
          if (r.passed) markExercise(block.closest('.exercise'), true, false);
        }
      } catch (e) {
        inner.textContent = '';
        inner.appendChild(el('pre', 'stderr', 'Python could not start: ' + e.message +
          '\nCheck your internet connection and reload the page.'));
      } finally {
        buttons.forEach(function (b) { b.disabled = false; });
      }
    }
    runBtn.addEventListener('click', function () { run(false); });
    if (submitBtn) submitBtn.addEventListener('click', function () { run(true); });

    var hint = block.querySelector('.hint-content');
    var hintBtn = block.querySelector('.toggle-hint');
    hintBtn.addEventListener('click', function () {
      hint.hidden = !hint.hidden;
      hintBtn.textContent = hint.hidden ? 'Show hints' : 'Hide hints';
    });
    var solBtn = block.querySelector('.show-solution');
    var saved = null;
    solBtn.addEventListener('click', function () {
      if (saved === null) { saved = getCode(); setCode(solution); solBtn.textContent = 'Hide solution'; }
      else { setCode(saved); saved = null; solBtn.textContent = 'Show solution'; }
    });
    block.querySelector('.reset').addEventListener('click', function () {
      setCode(src); saved = null; solBtn.textContent = 'Show solution';
      output.hidden = true; inner.textContent = '';
    });
  }

  /* ------------------------------------------------------------ choices */
  function initChoice(c) {
    c.querySelector('.check-choice').addEventListener('click', function () {
      var sel = c.querySelector('input:checked');
      c.querySelectorAll('.answer').forEach(function (a) { a.hidden = true; });
      if (!sel) return;
      sel.closest('.option').querySelector('.answer').hidden = false;
    });
    c.querySelectorAll('input').forEach(function (i) {
      i.addEventListener('change', function () { c.querySelectorAll('.answer').forEach(function (a) { a.hidden = true; }); });
    });
  }

  /* ------------------------------------------------------------ slides */
  function initDeck(d) {
    var slides = d.querySelectorAll('.slide');
    var notes = d.querySelector('.deck-notes');
    var count = d.querySelector('.deck-count');
    var prev = d.querySelector('.deck-prev'), next = d.querySelector('.deck-next');
    var i = 0;
    function show(n) {
      i = Math.max(0, Math.min(slides.length - 1, n));
      slides.forEach(function (s, k) { s.hidden = k !== i; });
      notes.innerHTML = slides[i].querySelector('.notes').innerHTML;
      count.textContent = (i + 1) + ' / ' + slides.length;
      prev.disabled = i === 0; next.disabled = i === slides.length - 1;
    }
    prev.addEventListener('click', function () { show(i - 1); });
    next.addEventListener('click', function () { show(i + 1); });
    d.tabIndex = 0;
    d.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') show(i + 1);
      if (e.key === 'ArrowLeft') show(i - 1);
    });
    show(0);
  }

  /* ------------------------------------------------------------ exercises */
  function markExercise(ex, value, advance) {
    if (!ex) return;
    var key = ex.dataset.key;
    if (value) done.add(key); else done.delete(key);
    saveDone(done);
    ex.classList.toggle('completed', value);
    ex.querySelector('.complete-label').textContent = value ? 'Completed ✓ (click to undo)' : 'Mark as completed';
    if (value && advance) {
      collapse(ex);
      var nxt = ex.nextElementSibling;
      if (nxt && nxt.classList.contains('exercise')) { expand(nxt); nxt.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    }
  }
  function expand(ex) {
    ex.classList.add('expanded');
    ex.querySelectorAll('.codeblock').forEach(initCodeBlock);
    if (window.renderMathInElement && !ex._math) {
      ex._math = true;
      window.renderMathInElement(ex, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false });
    }
    if (history.replaceState) history.replaceState(null, '', '#' + ex.id);
  }
  function collapse(ex) { ex.classList.remove('expanded'); }

  function initChapter() {
    var exs = document.querySelectorAll('.exercise');
    exs.forEach(function (ex) {
      if (done.has(ex.dataset.key)) markExercise(ex, true, false);
      var title = ex.querySelector('.ex-title');
      title.tabIndex = 0;
      title.setAttribute('role', 'button');
      function toggle() { if (ex.classList.contains('expanded')) collapse(ex); else expand(ex); }
      title.addEventListener('click', toggle);
      title.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
      ex.querySelector('.complete').addEventListener('click', function () {
        markExercise(ex, !ex.classList.contains('completed'), true);
      });
    });
    document.querySelectorAll('.choice').forEach(initChoice);
    document.querySelectorAll('.deck').forEach(initDeck);
    if (window.hljs) document.querySelectorAll('pre code').forEach(function (c) {
      if (!c.className) c.className = 'language-python';
      window.hljs.highlightElement(c);
    });
    var target = location.hash && document.getElementById(location.hash.slice(1));
    if (target && target.classList.contains('exercise')) { expand(target); target.scrollIntoView(); }
    else if (exs.length) expand(exs[0]);
  }

  function initIndex() {
    document.querySelectorAll('.chapter-card').forEach(function (card) {
      var cid = card.dataset.chapter, total = +card.dataset.count, n = 0;
      done.forEach(function (k) { if (k.indexOf('c' + cid + '-') === 0) n++; });
      if (n) card.querySelector('.chapter-progress').textContent = n + ' / ' + total + ' completed';
    });
  }


  /* ------------------------------------------------------------ theme switch */
  var THEME_KEY = 'gams-in-python:theme';
  function currentTheme() {
    var t = document.documentElement.getAttribute('data-theme');
    if (t) return t;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  function setThemeLabel(btn) {
    var dark = currentTheme() === 'dark';
    btn.textContent = dark ? '☀ Light' : '☾ Dark';
    btn.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
  }
  document.querySelectorAll('.theme-toggle').forEach(function (btn) {
    setThemeLabel(btn);
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem(THEME_KEY, next); } catch (err) { /* storage unavailable */ }
      setThemeLabel(btn);
    });
  });

  /* ------------------------------------------------------------ the wiggly logo joke */
  // Every click makes the logo wigglier (a smaller smoothing parameter, so to speak), up to a limit.
  var MAX_WIGGLE = 10, wiggle = 0;
  function wigglePath(level) {
    var cycles = 1.25 + 0.8 * level, amp = Math.min(10 + 0.7 * level, 16), pts = [];
    for (var i = 0; i <= 140; i++) {
      var x = 3 + 54 * i / 140;
      var y = 20 - amp * Math.sin(2 * Math.PI * cycles * (i / 140) - 0.35 * Math.PI) * (level ? 1 : 0.9);
      pts.push((i ? 'L' : 'M') + x.toFixed(2) + ' ' + y.toFixed(2));
    }
    return pts.join(' ');
  }
  function drawLogos() {
    document.querySelectorAll('.logo-wiggle path').forEach(function (p) { p.setAttribute('d', wigglePath(wiggle)); });
  }
  function toast(msg) {
    var t = document.createElement('div');
    t.className = 'wiggle-toast'; t.setAttribute('role', 'status'); t.textContent = msg;
    document.body.appendChild(t);
    requestAnimationFrame(function () { t.classList.add('show'); });
    setTimeout(function () { t.classList.remove('show'); setTimeout(function () { t.remove(); }, 500); }, 4200);
  }
  drawLogos();
  document.addEventListener('click', function (e) {
    if (wiggle >= MAX_WIGGLE) return;
    if (e.target.closest('.codeblock, .CodeMirror, input, label, textarea')) return;
    wiggle++;
    drawLogos();
    if (wiggle === MAX_WIGGLE) toast('λ → 0: maximum wiggliness reached. This logo is now over-fitted. End of the joke.');
  });

  initChapter();
  initIndex();
  // Expose for debugging and automated tests.
  window.gamsCourse = { runPython: runPython, getPython: getPython };
})();
