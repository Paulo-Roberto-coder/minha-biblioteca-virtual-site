// Páginas de confirmação de e-mail e troca de senha do Folheia (empacotado em assets/auth.js).
import { createClient } from '@supabase/supabase-js';

const sb = createClient('https://ifthyhswvxagxgotyzqa.supabase.co', 'sb_publishable_qn4lPLMv7s0ODG8gOQby1Q_k1pSxPf6', {
  auth: { persistSession: false, autoRefreshToken: false, detectSessionInUrl: false },
});

const $ = (s) => document.querySelector(s);
const params = new URLSearchParams(location.search);
const hash = new URLSearchParams(location.hash.slice(1));
const show = (id) => { document.querySelectorAll('[data-state]').forEach((el) => el.classList.toggle('hidden', el.dataset.state !== id)); };

function linkError() {
  const desc = params.get('error_description') || hash.get('error_description');
  if (desc) return /expired|invalid/i.test(desc) ? 'Este link expirou ou já foi usado.' : desc;
  return '';
}

export async function confirmPage() {
  const err = linkError();
  if (err) { $('#errMsg').textContent = err; show('error'); return; }
  const tokenHash = params.get('token_hash');
  const type = params.get('type') || 'email';
  if (!tokenHash) { show(params.get('code') ? 'ok' : 'error'); return; }
  const { error } = await sb.auth.verifyOtp({ token_hash: tokenHash, type });
  if (error) { $('#errMsg').textContent = /expired|invalid/i.test(error.message) ? 'Este link expirou ou já foi usado. Se você já confirmou antes, é só entrar no app.' : 'Não consegui confirmar agora. Tente abrir o link de novo.'; show('error'); return; }
  await sb.auth.signOut().catch(() => {});
  show('ok');
}

const checks = (pw) => [
  pw.length >= 8, /[A-ZÀ-Ý]/.test(pw), /[a-zß-ÿ]/.test(pw), (pw.match(/[0-9]/g) || []).length >= 2, /[^A-Za-z0-9À-ÿ\s]/.test(pw),
];

export async function passwordPage() {
  const err = linkError();
  if (err) { $('#errMsg').textContent = err; show('error'); return; }
  const tokenHash = params.get('token_hash');
  if (!tokenHash) { $('#errMsg').textContent = 'Abra esta página pelo link que chegou no seu e-mail.'; show('error'); return; }
  const { error } = await sb.auth.verifyOtp({ token_hash: tokenHash, type: 'recovery' });
  if (error) { $('#errMsg').textContent = 'Este link expirou ou já foi usado. Peça um novo em "Esqueci a senha" no app.'; show('error'); return; }
  show('form');
  const form = $('#pwForm');
  const rules = [...document.querySelectorAll('.rules li')];
  form.pw.addEventListener('input', () => checks(form.pw.value).forEach((ok, i) => rules[i].classList.toggle('ok', ok)));
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const pw = form.pw.value;
    $('#formErr').textContent = '';
    if (!checks(pw).every(Boolean)) { $('#formErr').textContent = 'A senha ainda não cumpre todas as regras.'; return; }
    if (pw !== form.pw2.value) { $('#formErr').textContent = 'As duas senhas não são iguais.'; return; }
    form.querySelector('button').disabled = true;
    const { error: upErr } = await sb.auth.updateUser({ password: pw });
    if (upErr) { $('#formErr').textContent = /same|different/i.test(upErr.message) ? 'Use uma senha diferente da anterior.' : 'Não consegui salvar. Tente de novo.'; form.querySelector('button').disabled = false; return; }
    await sb.auth.signOut().catch(() => {});
    show('ok');
  });
}

window.Folheia = { confirmPage, passwordPage };
