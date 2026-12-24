// 部屋ページのデータを1か所で持ち、変わったことをイベントで知らせる。
// 機能: S4 3ページの骨組み
// 設計: docs/DESIGN.md 13.2、13.3
// 生成AI: 全部
// 人間の確認: 未

import { requestJson } from "../common/api.js";

export const WALLS = ["left", "front", "right"];

export const state = {
  roomId: Number(document.querySelector("#room-page").dataset.roomId),
  data: null,
  // C4 の API ができたら、reloadRoom() で一緒に取得する
  links: null,
  wall: "front",
  activeTag: null,
};

function notify(name, detail) {
  document.dispatchEvent(new CustomEvent(name, { detail }));
}

export async function reloadRoom() {
  state.data = await requestJson("GET", `/api/rooms/${state.roomId}`);
  notify("room:loaded");
}

export function setWall(wall) {
  if (!WALLS.includes(wall)) {
    throw new Error(`知らない壁です: ${wall}`);
  }
  state.wall = wall;
  notify("wall:changed", { wall });
}

export function setActiveTag(tag) {
  state.activeTag = tag;
  notify("tag:changed", { tag });
}
