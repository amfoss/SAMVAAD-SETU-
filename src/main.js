import Peer from 'peerjs';
import { getTopGuesses } from './model.js';

const $ = (id) => document.getElementById(id);
const status = $('status'), msgs = $('msgs'), msgInput = $('msgInput');
const muteBtn = $('muteBtn'), camBtn = $('camBtn');

let localStream, peer, conn, role = 'signer';
const targetId = location.hash.slice(1); // joiner opens .../#isl-1234

const micOn = () => { const t = localStream?.getAudioTracks()[0]; return !!t && t.enabled; };
const camOn = () => { const t = localStream?.getVideoTracks()[0]; return !!t && t.enabled; };

function addMsg(who, text) {
  const d = document.createElement('div');
  d.className = 'msg ' + who;
  d.textContent = text;
  msgs.appendChild(d);
  msgs.scrollTop = msgs.scrollHeight;
}

function send(obj) {
  if (!conn || !conn.open) { status.textContent = 'Not connected yet'; return false; }
  conn.send(obj);
  return true;
}

function updateControls() {
  muteBtn.textContent = micOn() ? 'Mic on' : 'Mic off';
  muteBtn.classList.toggle('off', !micOn());
  camBtn.textContent = camOn() ? 'Camera on' : 'Camera off';
  camBtn.classList.toggle('off', !camOn());
  $('selfBox').classList.toggle('cam-off', !camOn());
  $('selfBadge').classList.toggle('show', !micOn());
}

function sendState() {
  if (conn && conn.open) conn.send({ type: 'state', mic: micOn(), cam: camOn() });
}

function showRemoteState(d) {
  const parts = [];
  if (!d.mic) parts.push('Mic off');
  if (!d.cam) parts.push('Camera off');
  const b = $('remoteBadge');
  b.textContent = 'Other person: ' + parts.join(', ');
  b.classList.toggle('show', parts.length > 0);
}

function speak(text) {
  if (!('speechSynthesis' in window)) return;
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'en-IN';
  speechSynthesis.speak(u);
}

function setupConn(c) {
  conn = c;
  c.on('open', () => {
    status.textContent = 'Connected';
    $('linkBox').hidden = true;
    sendState();
  });
  c.on('data', (d) => {
    if (d.type === 'chat') addMsg('them', d.text);
    if (d.type === 'state') showRemoteState(d);
    if (d.type === 'speech') {           // hearing user -> signer
      $('heardBox').textContent = d.text;
      addMsg('them', 'Said: ' + d.text);
    }
    if (d.type === 'caption') {          // signer -> hearing user
      $('captionBox').textContent = d.word;
      addMsg('them', 'Signed: ' + d.word);
      speak(d.word);
    }
  });
}

function callPeer(id) {
  const call = peer.call(id, localStream);
  call.on('stream', (s) => { $('remoteVideo').srcObject = s; });
  setupConn(peer.connect(id));
}

// ---- Start ----
$('startBtn').addEventListener('click', async () => {
  try {
    role = document.querySelector('input[name="role"]:checked').value;
    localStream = await navigator.mediaDevices.getUserMedia({
      video: { facingMode: 'user' }, audio: true,
    });
    $('myVideo').srcObject = localStream;
    $('startBtn').hidden = true;
    $('roleBox').hidden = true;
    $('signerPanel').hidden = role !== 'signer';
    $('hearingPanel').hidden = role !== 'hearing';
    updateControls();
    speechSynthesis?.speak(new SpeechSynthesisUtterance('')); // unlock voice on phones

    peer = new Peer('isl-' + Math.floor(1000 + Math.random() * 9000));
    peer.on('open', (id) => {
      if (targetId) {
        status.textContent = 'Joining call...';
        callPeer(targetId);
      } else {
        $('linkText').textContent = location.origin + '/#' + id;
        $('linkBox').hidden = false;
        status.textContent = 'Waiting for the other person to open the link';
      }
    });
    peer.on('call', (call) => {
      call.answer(localStream);
      call.on('stream', (s) => { $('remoteVideo').srcObject = s; });
    });
    peer.on('connection', setupConn);
    peer.on('error', (e) => { status.textContent = 'Peer error: ' + e.type; });
  } catch (err) {
    status.textContent = 'Error: ' + err.name;
  }
});

$('copyBtn').addEventListener('click', () => {
  navigator.clipboard.writeText($('linkText').textContent);
  status.textContent = 'Link copied';
});

// ---- Chat ----
function sendChat() {
  const text = msgInput.value.trim();
  if (!text) return;
  if (send({ type: 'chat', text })) { addMsg('me', text); msgInput.value = ''; }
}
$('sendBtn').addEventListener('click', sendChat);
msgInput.addEventListener('keydown', (e) => { if (e.key === 'Enter') sendChat(); });

// ---- Mic and camera ----
muteBtn.addEventListener('click', () => {
  const t = localStream?.getAudioTracks()[0];
  if (!t) return;
  t.enabled = !t.enabled;
  updateControls();
  sendState();
});
camBtn.addEventListener('click', () => {
  const t = localStream?.getVideoTracks()[0];
  if (!t) return;
  t.enabled = !t.enabled;
  updateControls();
  sendState();
});

// ---- Signer: detect (mock), confirm, send ----
$('detectBtn').addEventListener('click', async () => {
  const box = $('guesses');
  box.textContent = 'Detecting...';
  const res = await getTopGuesses();
  box.textContent = '';
  if (res.notSure || res.guesses.length === 0) {
    box.textContent = 'Not sure. Please sign again.';
    return;
  }
  res.guesses.forEach((g) => {
    const b = document.createElement('button');
    b.innerHTML = g.word + ' <small>' + Math.round(g.confidence * 100) + '%</small>';
    b.addEventListener('click', () => {
      if (send({ type: 'caption', word: g.word })) {
        addMsg('me', 'Signed: ' + g.word);
        box.textContent = 'Sent: ' + g.word;
      }
    });
    box.appendChild(b);
  });
  const none = document.createElement('button');
  none.textContent = 'None of these';
  none.addEventListener('click', () => { box.textContent = 'Cancelled. Sign again.'; });
  box.appendChild(none);
});

// ---- Hearing user: speech to text ----
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
let rec, listening = false;

$('speakBtn').addEventListener('click', () => {
  if (!SR) { status.textContent = 'Speech recognition is not supported in this browser'; return; }
  const btn = $('speakBtn');
  if (listening) {
    listening = false;
    rec.stop();
    btn.textContent = 'Start speaking';
    btn.classList.remove('live');
    $('interim').textContent = '';
    return;
  }
  rec = new SR();
  rec.lang = 'en-IN';
  rec.continuous = true;
  rec.interimResults = true;
  rec.onresult = (e) => {
    let interim = '';
    for (let i = e.resultIndex; i < e.results.length; i++) {
      const r = e.results[i];
      if (r.isFinal) {
        const text = r[0].transcript.trim();
        if (text && send({ type: 'speech', text })) addMsg('me', 'Said: ' + text);
      } else {
        interim += r[0].transcript;
      }
    }
    $('interim').textContent = interim;
  };
  rec.onerror = (e) => { status.textContent = 'Speech error: ' + e.error; };
  rec.onend = () => { if (listening) { try { rec.start(); } catch (e) {} } };
  listening = true;
  rec.start();
  btn.textContent = 'Stop speaking';
  btn.classList.add('live');
});
