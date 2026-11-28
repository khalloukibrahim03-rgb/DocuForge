
(() => {
  const $ = (id) => document.getElementById(id);
  const statusBox = $('jobStatus');
  const generate = $('generate');
  let pollHandle = null;
  let activeJob = null;
  const setStatus = (message, error = false) => {
    statusBox.hidden = false;
    statusBox.textContent = message;
    statusBox.style.borderColor = error ? '#9b4545' : '#42647b';
    statusBox.style.background = error ? '#32191d' : '#142536';
    statusBox.style.color = error ? '#ffc2c2' : '#cce7f7';
  };
  async function api(path, options = {}) {
    const response = await fetch(path, { ...options, headers: { 'Content-Type': 'application/json', ...(options.headers || {}) } });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(data.message || data.error || ('HTTP ' + response.status));
    return data;
  }
  async function checkEngine() {
    try {
      const health = await api('/api/health');
      $('engineStatus').innerHTML = '<i class="status-dot" style="background:var(--cyan)"></i>محرك الإنتاج متصل';
      $('engineNote').textContent = 'تم الاتصال بخادم الإنتاج. يمكنك إنشاء مشروع ومتابعة حالة التصدير هنا.';
      generate.disabled = false;
      generate.title = '';
      return health;
    } catch {
      $('engineStatus').innerHTML = '<i class="status-dot" style="background:var(--gold)"></i>المحرك غير متصل';
      $('engineNote').textContent = 'افتح محرك DocuForge أولاً على نفس الخادم ثم أعد تحميل هذه الصفحة.';
      generate.disabled = true;
      generate.title = 'محرك الإنتاج غير متصل';
      return null;
    }
  }
  async function poll(jobId) {
    try {
      const response = await api('/api/jobs/' + encodeURIComponent(jobId));
      const job = response.data || response;
      setStatus('الحالة: ' + job.status + ' · المرحلة: ' + job.phase + ' · ' + (job.progress ?? 0) + '%\n' + (job.message || ''));
      if (job.status === 'completed') {
        clearInterval(pollHandle);
        generate.disabled = false;
        const videoUrl = job.videoUrl || job.video?.videoUrl;
        const downloadUrl = job.downloadUrl || job.video?.downloadUrl || videoUrl;
        if (!videoUrl) {
          setStatus('أعلن المحرك اكتمال المهمة، لكنه لم يُرجع رابط ملف MP4. لن نعتبر التصدير ناجحاً.', true);
          return true;
        }
        $('result').hidden = false;
        $('preview').muted = true;
        $('preview').src = videoUrl;
        $('download').href = downloadUrl;
        $('download').textContent = 'تحميل الفيلم النهائي MP4';
        setStatus('اكتمل إنتاج الفيديو الصامت. تمت إزالة المسار الصوتي من ملف MP4. راجع المعاينة ثم حمّل الفيديو لإضافة صوتك لاحقاً.');
        return true;
      } else if (job.status === 'failed' || job.status === 'cancelled') {
        clearInterval(pollHandle);
        generate.disabled = false;
        setStatus('لم يكتمل التصدير: ' + (job.error || job.message || job.status), true);
        return true;
      }
      return false;
    } catch (error) {
      setStatus('تعذّر قراءة حالة المهمة: ' + error.message, true);
      return false;
    }
  }
  generate.addEventListener('click', async () => {
    const title = $('topic').value.trim();
    const script = $('script').value.trim();
    if (!title || script.length < 10 || script.length > 50000) {
      setStatus('أدخل عنواناً وسكريبتاً بين 10 و50,000 حرف.', true);
      return;
    }
    generate.disabled = true;
    $('result').hidden = true;
    setStatus('يتم إرسال المشروع إلى محرك الإنتاج...');
    try {
      const accepted = await api('/api/jobs', {
        method: 'POST',
        body: JSON.stringify({
          title, script,
          orientation: $('format').value.includes('عمودي') ? 'portrait' : 'landscape',
          language: 'english',
          backgroundMusic: '',
          musicVolume: 0,
          showText: false,
          skipReview: true,
          exportCaptions: false
        })
      });
      const job = accepted.data || accepted;
      activeJob = job.jobId;
      setStatus('تم قبول المشروع. رقم المهمة: ' + activeJob + '\nيعمل محرك الإنتاج الآن؛ يمكنك إبقاء هذه الصفحة مفتوحة لمتابعة الحالة.');
      const terminal = await poll(activeJob);
      if (!terminal) pollHandle = setInterval(async () => { if (await poll(activeJob)) clearInterval(pollHandle); }, 3000);
    } catch (error) {
      generate.disabled = false;
      setStatus('تعذّر بدء الإنتاج: ' + error.message, true);
    }
  });
  $('clear').addEventListener('click', () => {
    $('topic').value = '';
    $('script').value = '';
    statusBox.hidden = true;
    $('result').hidden = true;
  });
  checkEngine();
})();
