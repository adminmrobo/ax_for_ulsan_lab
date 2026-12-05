// 울산 AX 연구소 · 3D 장면 (기준: 제조 AX 연구실) — 챕터마다 다른 작업대 (흰 배경 공장)
import { P, processLine, wall } from './sf3d.js';

const COL = Object.assign({ '도입': '#1e55c8', '특화': '#0b7a86', '실습': '#a35c00' }, (typeof window !== 'undefined' && window.STAGECOL) || {});
function hudButtons(stage, items, onPick, start = 0) {
  const h = stage.querySelector('#hud2'); if (!h) return;
  h.innerHTML = '';
  items.forEach((t, i) => { const b = document.createElement('button'); b.className = 'bt'; b.type = 'button'; b.textContent = t; b.onclick = () => { h.querySelectorAll('.bt').forEach(x => x.classList.remove('on')); b.classList.add('on'); onPick(i); }; h.appendChild(b); });
  h.children[start] && h.children[start].classList.add('on');
}
const sign = (api, text, x, z, col, size = 1) => api.label(text, { x, y: 4.6, z, size, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: col });

export const scenes = {

  // 저장소 첫 화면 · 울산 공장단지 — 건물 하나가 연구실 하나
  complex: {
    opts: { cam: [0, 26, 40], target: [0, 3, -2], maxD: 100, ground: 110 },
    async build(api, stage) {
      const S = window.SITES3D || [], by = k => S.find(s => s.key === k) || { ko: k, col: '#888', n: 0, built: 0, href: k + '/index.html' };
      const go = s => () => { location.href = s.href; };
      const tipOf = s => `<b>${s.ko} AX 연구실</b><br>${s.n}챕터 · 해설 ${s.built}개 열림<br>${s.line || ''}<br>누르면 그 건물(3D)로 이동`;
      // 도로 · 광장
      api.box(80, .05, 6, '#c3ccd3', { y: .03, z: 9, shadow: false }); api.box(6, .05, 40, '#c3ccd3', { y: .03, x: 0, z: -6, shadow: false });
      for (let x = -38; x < 40; x += 5) api.box(2.2, .06, .25, '#ffffff', { x, y: .07, z: 9, shadow: false });
      api.cyl(6.5, .12, '#e7ecf0', { x: 0, z: 9, seg: 40, shadow: false });
      // 나무
      [[-30, 2], [-30, -10], [30, 2], [30, -14], [-14, 15], [14, 15], [-22, 15], [22, 15]].forEach(([x, z]) => { api.cyl(.25, 1.4, '#7a5a3a', { x, z }); api.cyl(.1, 2.6, '#4c9a5b', { x, z, y: 2.6, r2: 1.4, seg: 10 }); });
      // 가운데 · 공통과정 교육관
      const C = by('common');
      api.box(14, 5, 9, '#f4f7fb', { x: 0, z: -12, y: 2.5, tip: tipOf(C), onClick: go(C) });
      api.box(14.2, .5, 9.2, C.col, { x: 0, z: -12, y: 5.25, m: { emissive: C.col, emissiveIntensity: .25 } });
      api.cyl(3, 1.6, '#dfe8f6', { x: 0, z: -12, y: 6.3, r2: 1.2, seg: 32, tip: tipOf(C), onClick: go(C) });
      for (let k = -2; k <= 2; k++) api.box(1.8, 2.6, .05, '#bcd3f3', { x: k * 2.6, y: 2.2, z: -7.47, m: { emissive: '#bcd3f3', emissiveIntensity: .3 } });
      api.label('공통과정 · 교육관', { x: 0, y: 9.4, z: -12, size: 1.9, bg: 'rgba(255,255,255,.97)', color: '#16212b', border: C.col, onClick: go(C), tip: tipOf(C) });
      // 왼쪽 · 경영지원 사무동 (유리 타워)
      const M = by('management');
      const fl = 7;
      for (let f = 0; f < fl; f++) {
        api.box(8, 1.9, 8, f % 2 ? '#d6ecee' : '#ffffff', { x: -20, z: -6, y: .95 + f * 2, tip: tipOf(M), onClick: go(M) });
        api.box(8.05, .5, 8.05, '#9fd3d8', { x: -20, z: -6, y: 1.25 + f * 2, m: { emissive: '#9fd3d8', emissiveIntensity: .35 }, shadow: false });
      }
      api.box(8.4, .4, 8.4, M.col, { x: -20, z: -6, y: fl * 2 + .2, m: { emissive: M.col, emissiveIntensity: .3 } });
      api.label('경영지원 · 사무동', { x: -20, y: fl * 2 + 2, z: -6, size: 1.9, bg: 'rgba(255,255,255,.97)', color: '#16212b', border: M.col, onClick: go(M), tip: tipOf(M) });
      // 오른쪽 · 제조업 공장동 (톱날 지붕 · 굴뚝 · 탱크)
      const F = by('manufacturing');
      api.box(16, 4, 10, '#eef0f2', { x: 20, z: -6, y: 2, tip: tipOf(F), onClick: go(F) });
      for (let k = 0; k < 5; k++) { const r = api.box(3.2, 1.6, 10, k % 2 ? F.col : '#c98a3a', { x: 20 - 6.4 + k * 3.2, z: -6, y: 4.8 }); r.rotation.z = .35; }
      const ch = api.cyl(.7, 9, '#9aa5aa', { x: 26.5, z: -10, y: 4.5 });
      P.tank(api, { x: 30, z: -1, r: 1.3, h: 3, tip: '<b>저장 탱크</b><br>제조업 공장동' });
      P.tank(api, { x: 30, z: -5, r: 1.1, h: 2.6 });
      const smoke = []; for (let k = 0; k < 4; k++) { const b = api.cyl(.5, .5, '#e6eaee', { x: 26.5, z: -10, y: 9.5, seg: 10, shadow: false }); smoke.push(b); }
      api.tick(t => smoke.forEach((b, k) => { const u = (t * .25 + k / 4) % 1; b.position.y = 9.4 + u * 5; b.scale.setScalar(.6 + u * 1.6); b.position.x = 26.5 + u * 1.5; }));
      api.label('제조업 · 공장동', { x: 20, y: 8.2, z: -6, size: 1.9, bg: 'rgba(255,255,255,.97)', color: '#16212b', border: F.col, onClick: go(F), tip: tipOf(F) });
      // 도로를 오가는 지게차 상자
      const cart = api.box(1.6, 1, 1, '#f1b646', { y: .6, z: 8, tip: '<b>단지 셔틀</b><br>세 건물을 오갑니다' });
      api.tick(t => { cart.position.x = Math.sin(t * .35) * 30; });
      // 광장의 연구실 식구 아홉 명
      const cast = [['doctor', 'wave', '박사 · 심판'], ['haru', 'wave', '조수 하루'], ['fruitfly', 'think', '초파리 연구원'], ['sia', 'wave', '인턴 시아'], ['x1', 'wave', 'X1'], ['x2', 'wave', 'X2'], ['jupanbot', 'cheer', '주판봇'], ['moa', 'cheer', '인턴 모아'], ['x3', 'wave', 'X3']];
      await api.chars(cast.map(([key, pose, tip], k) => ({ key, pose, tip, x: Math.cos(Math.PI * (k / 8)) * -5.2, z: 9 + Math.sin(Math.PI * (k / 8)) * 2.4, unit: 2.2 })));
    }
  },

  // 과정 첫 화면 · 건물 대시보드 — 층 = 단계, 방 = 챕터 (단면으로 자른 건물)
  hub: {
    opts: { cam: [0, 15, 44], target: [0, 5.2, 0], maxD: 90, ground: 80 },
    async build(api, stage) {
      const C = window.CHAPS || [];
      const names = [...new Set(C.map(c => c.stage))];
      const groups = names.map(st => C.filter(c => c.stage === st));
      const gap = 2.45, H = 4.2, maxN = Math.max(1, ...groups.map(g => g.length));
      const W = maxN * gap + 4, D = 6;
      const tint = ['#e3ebf8', '#dcefef', '#f6ead9', '#eadcf3'];
      // 기둥 · 뒷벽 · 지붕
      [-W / 2, W / 2].forEach(x => api.box(.5, H * names.length + .4, .5, '#8a96a3', { x, z: -D / 2, y: (H * names.length + .4) / 2, shadow: false }));
      api.box(W, H * names.length, .2, '#f4f7fa', { x: 0, z: -D / 2 - .2, y: H * names.length / 2, shadow: false });
      api.box(W + .6, .35, D + .6, '#2a2f3a', { x: 0, y: H * names.length + .2, z: 0 });
      api.label(`${stage.dataset.series || 'AX 연구실'} — ${C.length}개 방 · ${names.length}층`, { x: 0, y: H * names.length + 1.6, z: 0, size: 1.1, bg: 'rgba(22,33,43,.92)', color: '#ffffff', border: '#16212b' });
      groups.forEach((list, fi) => {
        const st = names[fi], y0 = fi * H, x0 = -(list.length - 1) * gap / 2;
        api.box(W, .3, D, tint[fi % tint.length], { x: 0, y: y0 + .15, z: 0 });
        api.box(W, .08, .1, COL[st], { x: 0, y: y0 + .32, z: D / 2, shadow: false, m: { emissive: COL[st], emissiveIntensity: .4 } });
        api.label(`${fi + 1}F · ${st}`, { x: -W / 2 - 3.2, y: y0 + 1.8, z: 1, size: 1.5, bg: 'rgba(255,255,255,.97)', color: '#16212b', border: COL[st] });
        list.forEach((c, i) => {
          const x = x0 + i * gap, z = -.4, go = () => { location.href = c.href; };
          const tip = `<b>챕터 ${c.num} · ${c.title}</b><br>${fi + 1}층 ${c.stage} · ${c.kind}<br>${c.built ? '해설 열림' : '준비 중'} — 누르면 이동`;
          if (c.built) {
            api.box(1.9, 2.3, 2.2, '#ffffff', { x, z, y: 1.45 + y0, tip, onClick: go });
            api.box(1.92, .3, 2.22, COL[st], { x, z, y: 2.6 + y0 + .15, m: { emissive: COL[st], emissiveIntensity: .35 } });
            api.box(1.1, .6, .05, '#5ee39c', { x, z: z + 1.12, y: 1.6 + y0, m: { emissive: '#5ee39c', emissiveIntensity: .6 } });
          } else {
            api.box(1.9, 2.3, 2.2, '#dfe5ea', { x, z, y: 1.45 + y0, tip, onClick: go });
          }
          api.label(c.num, { x, y: y0 + 3.4, z: z + .6, size: .5, bg: c.built ? 'rgba(255,255,255,.97)' : 'none', color: c.built ? '#16212b' : '#5b6874', border: c.built ? COL[st] : undefined, onClick: go, tip });
        });
      });
      // 층을 오가는 승강기
      const lift = api.box(1.6, 2.2, 1.6, '#f1b646', { x: W / 2 + 1.4, y: 1.4, z: 0, tip: '<b>승강기</b><br>아래층(먼저 배우는 단계)에서 위층으로' });
      api.box(.15, H * names.length, .15, '#8a96a3', { x: W / 2 + 2.3, y: H * names.length / 2, z: 0, shadow: false });
      api.tick(t => { const u = (Math.sin(t * .5) + 1) / 2; lift.position.y = 1.4 + u * H * (names.length - 1); });
      if (stage.dataset.practice !== '0') P.packer(api, { x: W / 2 + 6, z: 4, tip: '<b>마지막 장 · 실전 연습장</b><br>누르면 이동', onClick: () => { location.href = 'practice/index.html'; } });
      const cast = [['doctor', 'wave', '박사 · 심판'], ['haru', 'wave', '조수 하루'], ['fruitfly', 'think', '초파리 연구원 · 초파리팀 조장'], ['sia', 'wave', '인턴 시아'], ['x1', 'wave', 'X1'], ['x2', 'wave', 'X2'], ['jupanbot', 'cheer', '주판봇 · 주판봇팀 조장'], ['moa', 'cheer', '인턴 모아'], ['x3', 'wave', 'X3']];
      await api.chars(cast.map(([key, pose, tip], k) => ({ key, pose, tip, x: -10 + k * 2.5, z: D / 2 + 3.2, unit: 2.1 })));
    }
  },

  // 챕터 1 · 160시간 지도 — 세 단계 단상과 네 가지 산출물
  ch01: {
    opts: { cam: [0, 16, 22], target: [0, 1.5, 0], maxD: 50 },
    async build(api, stage) {
      wall(api, { title: '160시간 지도 — 도입 · 특화 · 실습', len: 44, z: -8 });
      const S = [['공통 40H\n(온라인 선수학습)', 40, '#1e55c8', -9], ['특화 60H', 60, '#0b7a86', 0], ['실습 60H', 60, '#a35c00', 9]];
      S.forEach(([t, h, c, x]) => { const H = h / 20; api.box(6, H, 4, c, { x, z: -1, tip: `<b>${t.replace('\n', ' ')}</b><br>높이는 시간에 비례` }); api.label(t, { x, y: H + 1.6, z: -1, size: t.includes('\n') ? 1.4 : .8, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: c }); });
      const O = [['출강 커리큘럼', -9], ['교안', -3], ['실습 데이터셋', 3], ['Demo Day', 9]];
      O.forEach(([t, x], i) => { const b = api.box(1.6, 1.2, 1.6, '#f1b646', { x, z: 5, tip: `<b>산출물 ${i + 1}</b><br>${t}` }); api.label(t, { x, y: 2.2, z: 5, size: .55 }); api.tick(tt => { b.position.y = .6 + .08 * Math.sin(tt * 2 + i); }); });
      await api.chars([{ key: 'doctor', x: -2.5, z: 8.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'haru', x: 0, z: 8.7, pose: 'think', tip: '조수 하루', unit: 2.1 }, { key: 'moa', x: 2.5, z: 8.5, pose: 'cheer', tip: '인턴 모아', unit: 2 }]);
    }
  },

  // 챕터 2 · AI 지도 — 포함관계 고리 네 개
  ch02: {
    opts: { cam: [0, 20, 20], target: [0, 0, 0], maxD: 50 },
    async build(api, stage) {
      const R = [['인공지능', 9, '#c7d8f5', .3], ['머신러닝', 6.6, '#9fc3ea', .6], ['딥러닝', 4.3, '#6fa3dd', .9], ['생성형 AI', 2.1, '#f1b646', 1.2]];
      const rings = R.map(([t, r, c, h], i) => { const m = api.cyl(r, h, c, { x: 0, z: 0, seg: 48, tip: `<b>${t}</b><br>${['사람의 판단을 흉내 내는 모든 시도 (규칙 기반 포함)', '사람이 정해 준 특징을 보고 데이터에서 규칙을 찾는다', '특징까지 스스로 찾아내며 규칙을 찾는다', '딥러닝 안의 한 갈래 — 새 결과물을 만들어 낸다'][i]}` }); api.label(t, { x: -r + .9, y: h + 1.1, z: r * .55, size: .8, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: '#1e55c8' }); return m; });
      const ex = [['설비 알람 조건식', 7.6, 0], ['불량 예측 모델', 5.4, 1], ['이미지 결함 검출', 3.2, 2], ['보고서 초안 챗봇', 0, 3]];
      ex.forEach(([t, r, k], i) => { const a = -.6 - i * .35; const x = Math.cos(a) * r, z = Math.sin(a) * r * -1; api.box(.8, .8, .8, '#ffffff', { x, z, y: R[k][3] + .4, tip: `<b>${t}</b><br>→ ${R[k][0]}` }); });
      let sel = -1; hudButtons(stage, ['모두 보기', '인공지능', '머신러닝', '딥러닝', '생성형 AI'], i => { sel = i - 1; rings.forEach((m, j) => { m.material = api.mat(sel < 0 || j === sel ? R[j][2] : '#e6ebef'); }); });
      await api.chars([{ key: 'doctor', x: -10, z: 7, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'haru', x: 10, z: 7, pose: 'think', tip: '조수 하루', unit: 2.1 }]);
    }
  },

  // 챕터 5 · 1년 기록의 네 국면 — 문 네 개를 지나는 길
  ch05: {
    opts: { cam: [0, 15, 22], target: [0, 1, 0], maxD: 50 },
    async build(api, stage) {
      wall(api, { title: 'AX 프로젝트 1년 — 네 국면', len: 44, z: -8 });
      const G = [['1국면 기대', '#13733a'], ['2국면 마찰', '#a35c00'], ['3국면 정체', '#c9302c'], ['4국면 정리', '#5b6874']];
      api.box(32, .1, 2.4, '#c9d3da', { x: 0, z: 0, y: .05, shadow: false });
      const lamps = G.map(([t, c], i) => { const x = -12 + i * 8; P.gate(api, { x, z: 0, color: c, tip: `<b>${t}</b>` }); api.label(t, { x, y: 4, z: 0, size: .75, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: c }); return x; });
      const walker = api.box(.7, .7, .7, '#1e55c8', { y: .45 });
      api.tick(t => { const u = (t * .06) % 1; walker.position.x = -15 + 30 * u; });
      P.panel(api, { x: -14, z: 4, tip: '<b>숫자에서 시작</b><br>주 10시간 → 3시간 같은 목표 숫자' });
      P.sensor(api, { x: 14, z: 4, tip: '<b>2~4주 파일럿</b><br>작게 시험하고 넓힌다', color: '#5ee39c' });
      await api.chars([{ key: 'doctor', x: -3, z: 5.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'fruitfly', x: 0, z: 5.8, pose: 'think', tip: '초파리 연구원', unit: 2 }, { key: 'jupanbot', x: 3, z: 5.5, pose: 'idle', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 챕터 6 · 하네스 5단계 라인 + 불량 파레토 막대
  ch06: {
    opts: { cam: [2, 17, 24], target: [0, 1, -1], maxD: 55 },
    async build(api, stage) {
      wall(api, { title: '하네스 공정 — 러프 지시에서 원샷 호출까지', len: 44, z: -10 });
      processLine(api, [
        { type: 'panel', name: '러프 지시', tip: '목적·독자·형식만 적어 첫 초안' },
        { type: 'sensor', name: '피드백 3축', tip: '형식·내용·톤을 0~5점으로' },
        { type: 'cnc', name: '개선 4요소', tip: '역할·제약·예시·트리거' },
        { type: 'rack', name: '스킬 저장', tip: '제목·태그·본문·입력형식' },
        { type: 'robot', name: '원샷 호출', tip: '30분 → 5분' },
      ], { z: 2, x0: -16, items: 8, colors: ['#c9d3da', '#f1b646', '#82b8ff', '#5ee39c'] });
      const D = [['스크래치', 23], ['찍힘', 12], ['치수불량', 10], ['이물질', 7], ['미조립', 3]];
      let cum = 0; const x0 = 4;
      D.forEach(([t, v], i) => { cum += v; const h = v / 4; api.box(1.3, h, 1.3, i < 3 ? '#c9302c' : '#c9d3da', { x: x0 + i * 1.8, z: -5, tip: `<b>${t}</b> ${v}개<br>누적 ${(100 * cum / 55).toFixed(1)}%` }); api.label(`${t} ${v}`, { x: x0 + i * 1.8, y: h + .8, z: -5, size: .45 }); });
      api.label('불량 55개 파레토 (빨강 = 누적 80%를 넘기는 데 필요한 세 유형)', { x: x0 + 3.6, y: 7.4, z: -5, size: .55, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: '#c9302c' });
      await api.chars([{ key: 'doctor', x: -8, z: 6.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'haru', x: -5.5, z: 6.7, pose: 'think', tip: '조수 하루', unit: 2.1 }, { key: 'jupanbot', x: 9, z: 4, pose: 'cheer', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 챕터 3 · 문장 공장 (토큰 → 번호 → 의미 지도 → 확률 → 형식)
  ch03: {
    opts: { cam: [2, 17, 24], target: [0, 1, -1], maxD: 55 },
    async build(api, stage) {
      wall(api, { title: '문장 공장 — 글자가 숫자가 되고, 숫자가 다음 말을 고른다', len: 44, z: -10 });
      processLine(api, [
        { type: 'cutter', name: '토큰화', tip: '문장을 조각으로 나눈다 · 한글은 1.5~2배 토큰' },
        { type: 'panel', name: '번호 붙이기', tip: '조각마다 숫자 ID' },
        { type: 'sensor', name: '의미 지도', tip: '함께 쓰이는 말을 가까이' },
        { type: 'cnc', name: '확률 점수판', tip: '다음 조각 후보마다 점수' },
        { type: 'rack', name: '형식 강제', tip: '① 요약 ② 표 ③ 조치 · 없는 값은 [미기재]' },
      ], { z: 2, x0: -16, items: 8, colors: ['#c9d3da', '#f1b646', '#82b8ff', '#5ee39c'] });
      const D = [['결정했습니다', 55], ['공유했습니다', 30], ['인사했습니다', 12], ['노래했습니다', 3]];
      D.forEach(([t, v], i) => { const h = v / 9 + .2; api.box(1.3, h, 1.3, i === 0 ? '#0b7a86' : '#c9d3da', { x: 4 + i * 1.9, z: -5, tip: `<b>${t}</b> ${v}% (설명용)` }); api.label(`${v}%`, { x: 4 + i * 1.9, y: h + .7, z: -5, size: .45 }); });
      api.label('“오늘 아침 회의에서 ___” 다음 말 후보', { x: 6.9, y: 8, z: -5, size: .55, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: '#1e55c8' });
      await api.chars([{ key: 'doctor', x: -8, z: 6.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'haru', x: -5.5, z: 6.7, pose: 'think', tip: '조수 하루', unit: 2.1 }, { key: 'x3', x: 9, z: 4.5, pose: 'wave', tip: 'X3', unit: 1.9 }]);
    }
  },

  // 챕터 4 · 프롬프트 양산 라인 (금형 → 후보 → 선별)
  ch04: {
    opts: { cam: [2, 17, 24], target: [0, 1, -1], maxD: 55 },
    async build(api, stage) {
      wall(api, { title: '프롬프트 양산 — 금형 한 벌, 후보 여러 개, 기준으로 하나', len: 44, z: -10 });
      processLine(api, [
        { type: 'injection', name: '템플릿화', tip: '고정부 = 역할·대상·맥락·제약·형식·검증' },
        { type: 'panel', name: '변수화', tip: '{라인} {기간} {불량 지표} · 3~7개' },
        { type: 'robot', name: '대량 생성', tip: '복수 출력 · 변수 조합 표 · 변형 지시' },
        { type: 'gate', name: '선별', tip: '5축 1~5점 + 가중치' },
        { type: 'sensor', name: '평가·정착', tip: 'Before 40분 → After 15분 (가상 예시)' },
      ], { z: 2, x0: -16, items: 8, colors: ['#c9d3da', '#f1b646', '#82b8ff', '#5ee39c'] });
      for (let i = 0; i < 9; i++) { const ok = i === 4; api.box(.9, .9, .9, ok ? '#13733a' : '#c9d3da', { x: 3 + (i % 3) * 1.4, y: .45 + Math.floor(i / 3) * 1.0, z: -5, tip: ok ? '<b>선택된 후보</b><br>5축 가중 점수 1위' : '후보' }); }
      api.label('3 × 3 = 9개 후보 중 하나', { x: 4.4, y: 4.6, z: -5, size: .55, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: '#13733a' });
      await api.chars([{ key: 'doctor', x: -8, z: 6.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'fruitfly', x: -5.5, z: 6.7, pose: 'think', tip: '초파리 연구원', unit: 2 }, { key: 'jupanbot', x: 10, z: 4, pose: 'cheer', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 챕터 7 · 뉴스 공정 (검색 → 표 → 동향 → 결론 → 리스크 → 제안 → 검증)
  ch07: {
    opts: { cam: [2, 18, 26], target: [0, 1, -1], maxD: 58 },
    async build(api, stage) {
      wall(api, { title: '뉴스 공정 — 수십 건의 기사를 대표가 읽을 두 장으로', len: 48, z: -10 });
      processLine(api, [
        { type: 'hopper', name: '검색', tip: '검색 주소로 기사 모으기 · 링크 필수' },
        { type: 'rack', name: '표', tip: '날짜·매체·제목·핵심 한 줄·링크 — 맨 앞에' },
        { type: 'sensor', name: '동향', tip: '반복되는 흐름 3가지' },
        { type: 'panel', name: '결론', tip: '대표가 알아야 할 1줄' },
        { type: 'gate', name: '리스크', tip: '우리 회사 위험 3가지' },
        { type: 'robot', name: '제안', tip: '담당·기한이 있는 할 일' },
        { type: 'cnc', name: '검증', tip: '문장마다 표 번호 · 없으면 [확인필요]' },
      ], { z: 2, x0: -18, items: 9, colors: ['#c9d3da', '#f1b646', '#82b8ff', '#5ee39c'] });
      [30, 21, 8].forEach((v, i) => { const h = v / 6; api.box(1.6, h, 1.6, ['#c9d3da', '#82b8ff', '#0b7a86'][i], { x: 6 + i * 2.2, z: -5, tip: ['수집 30건', '중복 제거 21건', '관련 기사 약 8건'][i] + ' (예시)' }); api.label(['수집', '중복 제거', '표'][i] + ' ' + v, { x: 6 + i * 2.2, y: h + .7, z: -5, size: .45 }); });
      await api.chars([{ key: 'doctor', x: -9, z: 6.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'x1', x: -6.5, z: 6.7, pose: 'think', tip: 'X1', unit: 1.9 }, { key: 'jupanbot', x: 11, z: 4.5, pose: 'hold', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 챕터 8 · 환각 점검 공정
  ch08: {
    opts: { cam: [2, 17, 24], target: [0, 1, -1], maxD: 55 },
    async build(api, stage) {
      wall(api, { title: '환각 점검 — 관련성은 재지만 진위는 재지 않는다', len: 44, z: -10 });
      processLine(api, [
        { type: 'sensor', name: '관련성 계산', tip: '어울리면 답이 된다 · 모른다 스위치 없음' },
        { type: 'oven', name: '주의 나눔', tip: '볼 것이 늘면 각자의 몫이 준다', opts: { len: 3 } },
        { type: 'gate', name: '출처 고정', tip: '_01 저장 → _02 출처만 네이버로' },
        { type: 'panel', name: '4원칙', tip: '새 대화 · 지시는 뒤에 · 필요한 부분만 · [확인필요]', opts: { screen: '#f1b646' } },
        { type: 'cnc', name: '사람 검산', tip: '수치 · 고유명사 · 규격' },
      ], { z: 2, x0: -16, items: 8, colors: ['#c9d3da', '#f1b646', '#82b8ff', '#5ee39c'] });
      [20, 22, 31, 27].forEach((v, i) => { const h = v / 9; api.box(1.2, h, 1.2, i === 2 ? '#c9302c' : '#c9d3da', { x: 4 + i * 1.8, z: -5, tip: `후보 ${'ABCD'[i]} ${v}% — ${i === 2 ? '모두 낮아도 이것이 뽑힌다' : '낮음'}` }); });
      api.label('없는 규격 KS-QX 4820 — 그래도 답은 나온다', { x: 6.7, y: 6, z: -5, size: .55, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: '#c9302c' });
      await api.chars([{ key: 'doctor', x: -8, z: 6.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'fruitfly', x: -5.5, z: 6.7, pose: 'think', tip: '초파리 연구원', unit: 2 }, { key: 'jupanbot', x: 9.5, z: 4, pose: 'cheer', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 챕터 9~34 · 공정 흐름 작업대 (같은 틀, 챕터마다 다른 공정)
  ...Object.fromEntries(Object.entries({"ch09": ["하네스 종합 — 역할 · 형식 · 검증 · 사람", "#0b7a86", [["panel", "역할 · 규칙", "고정 작업 지시서"], ["gate", "입력 검사", "빠진 값 · 범위"], ["cnc", "생성", "AI 작업"], ["sensor", "검증", "출처 · 숫자 대조"], ["packer", "사람 승인", "최종 확인"]]], "ch10": ["나만의 강의 슬라이드 — 원고에서 슬라이드로", "#0b7a86", [["rack", "강의 원고", "교안 · 메모"], ["panel", "분량 계산", "(시간 − 실습) ÷ 장당 분"], ["cnc", "마스터 브리프", "6 × 6 규칙"], ["packer", "슬라이드 초안", "업종 바꾸기"]]], "ch11": ["하네스 한계 — 많이 쓸수록 나빠지는 순간", "#0b7a86", [["panel", "규칙 R1~R12", "충돌하는 짝"], ["oven", "과잉 지시", "길어지면 흐려짐"], ["gate", "한도 관문", "₩100,000 한도"], ["sensor", "적정량", "숫자로 뽑기"]]], "ch12": ["병목 찾기 — 사이클타임 · 가동률 · WIP", "#0b7a86", [["injection", "공정 A", "CT 짧음"], ["cnc", "공정 B", "실질 CT = CT ÷ 가동률"], ["rack", "WIP 대기", "앞에 쌓인 재공"], ["oven", "공정 C", "병목 후보"], ["packer", "출하", "라인 속도 = 병목 속도"]]], "ch13": ["텔레그램 자동화 ① — 세 가지 자동화", "#0b7a86", [["sensor", "알림", "정해진 때 보냄"], ["panel", "질문 응답", "퓨샷 봇"], ["cnc", "작업 처리", "셀 12개"], ["packer", "기록", "대화 로그"]]], "ch14": ["텔레그램 자동화 ② — 민감도와 안전 키워드", "#0b7a86", [["panel", "페르소나", "변수 6개"], ["gate", "안전 키워드", "119 · 안전관리자"], ["oven", "온도 조절", "softmax 온도"], ["sensor", "오븐 경보", "즉시 알림"]]], "ch15": ["n8n 자동화 ① — 블록 여섯 개", "#0b7a86", [["sensor", "트리거", "RSS · 일정"], ["cnc", "가공", "필터 · 요약"], ["panel", "RAG FAQ", "근거 붙이기"], ["packer", "발송", "텔레그램 · 메일"]]], "ch16": ["n8n 자동화 ② — 반복 · 승인 · 실행 횟수", "#0b7a86", [["sensor", "반복", "루프"], ["gate", "승인", "사람 확인 위치"], ["cnc", "실행", "월 실행 횟수"], ["panel", "요금 한도", "2,500회 넘으면"]]], "ch17": ["보고서 자동화 ① — 관측 · 근거 · 생산일보", "#0b7a86", [["sensor", "관측", "O / G 구분"], ["oven", "오븐 관리 한계", "±3σ 173.6~179.4"], ["panel", "사슬 정렬", "현상 → 원인 → 영향 → 조치"], ["packer", "생산일보", "한 장"]]], "ch18": ["보고서 자동화 ② — 기준서 v1 → v2", "#0b7a86", [["gate", "유효성", "-999 → 보류"], ["cnc", "항목 판정", "부등호 · 경계값"], ["panel", "종합", "하나라도 NG면 NG"], ["rack", "40건 결과", "OK 25 · NG 11 · 보류 4"]]], "ch19": ["SOP 한 페이지 앱 — 판정 · 검증 · 인쇄", "#0b7a86", [["panel", "점수 카드", "항목별 기준"], ["gate", "입력 검증", "빈 값 · 범위"], ["cnc", "판정", "토크 · 마모"], ["packer", "인쇄 보기", "현장 게시"]]], "ch20": ["분석 설계 — 분류인가 회귀인가", "#0b7a86", [["rack", "14개 열", "입력 · 출력 · 식별자"], ["gate", "누수 검사", "정답을 베낀 열"], ["panel", "JSON 약속", "출력 한 줄"], ["sensor", "MAE · RMSE", "채점 약속"]]], "ch21": ["중간 점검 ② — 시나리오 · Fail-Fast · 동료 평가", "#0b7a86", [["sensor", "시나리오 A · B · C", "출구 스위치"], ["gate", "응답 코드", "429 · 401 · 500"], ["cnc", "Fail-Fast", "사실 실패는 즉시 보고"], ["panel", "동료 평가", "다섯 항목"]]], "ch22": ["M1 복습 — 경계선 · 잔차", "#a35c00", [["sensor", "한 변수 경계", "토크 ≥ 45"], ["cnc", "두 변수 경계", "토크 또는 마모"], ["panel", "회귀 직선", "기울기 0.00396"], ["rack", "혼동표", "TP · FP · FN"]]], "ch23": ["M1 · M2 — AI에게 카드로 묻기", "#a35c00", [["panel", "카드 세 장", "역할 · 형식 · 예시"], ["cnc", "분류 답", "prediction · confidence"], ["gate", "신뢰도 기준", "아래는 사람 검토"], ["sensor", "회귀 답", "estimated_wear · rationale"]]], "ch24": ["분류기 — 나누고 · 배우고 · 채점한다", "#a35c00", [["rack", "층화 분할", "조각마다 불량 비율"], ["cnc", "학습", "학습용에서만"], ["panel", "혼동행렬", "TN · FP · FN · TP"], ["gate", "기준 선택", "놓침 vs 헛걸음 비용"]]], "ch25": ["댓글 분석 — 다섯 라벨과 보류", "#a35c00", [["rack", "댓글 400건", "A~E 라벨"], ["panel", "라벨 기준서", "넣는 예 · 빼는 예"], ["cnc", "확률 다섯 개", "합 100"], ["gate", "보류 · 연결", "숨김 · 담당자 · 사람"]]], "ch26": ["데이터 탐색 — 분포 · 관계 · OEE", "#a35c00", [["sensor", "한 열씩", "평균 · 중앙값 · σ"], ["panel", "두 열 관계", "산점도 · 상관"], ["oven", "가용률", "정지 손실"], ["cnc", "성능률", "속도 손실"], ["packer", "양품률", "품질 손실"]]], "ch27": ["불량 원인 — 층별 · 효과 크기 · 조합", "#a35c00", [["rack", "층별 비교", "라인 · 제품"], ["panel", "효과 크기 d", "휨 2.21 · 초음파 1.72"], ["cutter", "조합 규칙", "초음파 또는 휨"], ["gate", "규격 밖", "규격 안의 불량"]]], "ch28": ["이상 탐지 · 예지보전 — 보통 범위와 남은 시간", "#a35c00", [["sensor", "기준 구간", "정상의 보통 모습"], ["gate", "± 3σ", "밖이면 이상"], ["cnc", "남은 시간", "(0.70 − 지금) ÷ 0.00396"], ["panel", "알림 카드", "책임자 · 행동 · 시한"]]], "ch29": ["외관검사 ① — 사진은 숫자 150,528개", "#a35c00", [["sensor", "촬영", "검사 부위 자르기"], ["panel", "224 × 224 × 3", "÷ 127.5 − 1"], ["cnc", "다섯 클래스", "위치별 균열 · 정상 · 흐림"], ["gate", "신뢰도 · 보류", "격리 · 재촬영"]]], "ch30": ["외관검사 ② — 보강 · 5 × 5 · 현장", "#a35c00", [["rack", "데이터 보강", "회전 · 반전 · 밝기"], ["cnc", "재학습", "학습용에만"], ["panel", "5 × 5 혼동행렬", "놓친 균열 먼저"], ["sensor", "주간 점검", "판정 불가 비율"]]], "ch31": ["대시보드 — 놓친 고장을 맨 앞에", "#a35c00", [["panel", "그래프 고르기", "비교 · 추세 · 관계"], ["sensor", "KPI 카드", "위험 · 주의"], ["rack", "작업지시서 카드", "책임자 · 시한"], ["gate", "지표 배치", "FN → 재현율 → 정확도"]]], "ch32": ["종합 프로젝트 — 노트북에서 검사대로", "#a35c00", [["panel", "과제 선정", "다섯 기준 점수"], ["gate", "배포 방식", "A · C-2 · C-1 · B"], ["cnc", "대리 모델", "충실도 0.95"], ["packer", "판정기 앱", "HTML 한 장"]]], "ch33": ["커리큘럼 — 7 · 14 · 21시간과 꾸러미", "#a35c00", [["rack", "모듈", "7시간 뼈대 + 더하기"], ["panel", "개요안 비교", "평가자 셋"], ["cnc", "하네스 브리프", "강의 PDF"], ["packer", "실습 꾸러미", "🔒 강사 전용 분리"]]], "ch34": ["Demo Day — 10분 시연과 포트폴리오", "#a35c00", [["sensor", "도입", "현장 질문 하나"], ["cnc", "시연", "4분"], ["panel", "피드백", "칭찬 · 개선 · 질문"], ["packer", "포트폴리오", "네 가지 산출물"]]]}).map(([k, [title, col, st]]) => [k, {
    opts: { cam: [1, 15, 22], target: [0, 1, -1], maxD: 55 },
    async build(api, stage) {
      wall(api, { title, len: 44, z: -10 });
      const w = st.length > 4 ? 3 : 3.6, x0 = -(st.length * (w + 1.6) - 1.6) / 2;
      processLine(api, st.map(([type, name, tip]) => ({ type, name, tip, w })), { z: 1, x0, items: 9, colors: ['#c9d3da', '#f1b646', col, '#5ee39c'] });
      await api.chars([{ key: 'doctor', x: -7, z: 6.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'haru', x: -4.5, z: 6.7, pose: 'idle', tip: '조수 하루', unit: 2 }, { key: 'fruitfly', x: 4.5, z: 6.5, pose: 'think', tip: '초파리 연구원', unit: 2 }, { key: 'jupanbot', x: 7.5, z: 6.3, pose: 'cheer', tip: '주판봇', unit: 2.1 }]);
    }
  }])),

  // 실전 연습장 · 세 무대
  practice: {
    opts: { cam: [0, 13, 17], target: [0, 1, 0], maxD: 50 },
    async build(api, stage) {
      wall(api, { title: '실전 연습장 — 세 개의 무대', len: 44, z: -8 });
      const M = [['① 파레토 불량 공장', -11, '#c9302c', '#pareto'], ['② 하네스 점검실', 0, '#0b7a86', '#harness'], ['③ 문서 자동화 계산기', 11, '#1e55c8', '#docs']];
      M.forEach(([t, x, c, h]) => { api.box(8, .2, 6, '#ffffff', { x, z: 0, y: .1, tip: `<b>${t}</b><br>누르면 이 무대로`, onClick: () => { location.hash = h; } }); api.label(t, { x, y: 4.6, z: 0, size: .8, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: c, onClick: () => { location.hash = h; } }); });
      [6, 4, 3, 2, 1].forEach((v, i) => api.box(.8, v * .5, .8, i < 3 ? '#c9302c' : '#c9d3da', { x: -14 + i * 1.3, z: 0 }));
      P.cnc(api, { x: 0, z: 0, tip: '하네스 점검' }); P.panel(api, { x: 11, z: 0, tip: '문서 자동화' }); P.packer(api, { x: 12, z: -1.5 });
      await api.chars([{ key: 'doctor', x: -4, z: 5, pose: 'wave', tip: '박사', unit: 2.1 }, { key: 'haru', x: -1.5, z: 5.2, pose: 'idle', tip: '조수 하루', unit: 2 }, { key: 'fruitfly', x: 1.5, z: 5, pose: 'think', tip: '초파리 연구원', unit: 2 }, { key: 'jupanbot', x: 4, z: 5, pose: 'cheer', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 장면이 따로 없는 챕터의 기본 작업대
  slot: {
    opts: { cam: [0, 13, 18], target: [0, 1, 0], maxD: 40 },
    async build(api, stage) {
      const st = stage.dataset.stage || '특화', c = COL[st] || '#0b7a86';
      wall(api, { title: `챕터 ${stage.dataset.num ? +stage.dataset.num : ''}`, len: 28, z: -7 });
      const prop = { '도입': 'panel', '특화': 'cnc', '실습': 'sensor' }[st] || ['panel', 'cnc', 'sensor'][Object.keys(COL).indexOf(st) % 3] || 'cnc';
      P[prop](api, { x: 0, z: -1, tip: `<b>${stage.dataset.title || ''}</b><br>${st} 단계` });
      for (let i = 0; i < 6; i++) api.box(.5, .8, .5, i % 2 ? '#f1b646' : '#16212b', { x: -6 + i * 2.4, z: 3 });
      api.box(14, .12, .12, '#f1b646', { x: 0, z: 3, y: .9 });
      P.forklift(api, { x: 6, z: 0, tip: '자재를 옮기는 중' });
      api.label(stage.dataset.title || '', { x: 0, y: 4.4, z: -1, size: .8, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: c });
      await api.chars([{ key: 'jupanbot', x: -3, z: 5, pose: 'hold', tip: '주판봇', unit: 2.1 }, { key: 'doctor', x: 0, z: 5.3, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'x3', x: 3, z: 5, pose: 'wave', tip: 'X3', unit: 1.9 }]);
    }
  },
};
