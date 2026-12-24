// 枠を表示する。今は B3 ができるまでの仮の表示。
// 機能: B3 枠の表示（担当B）
// 設計: docs/DESIGN.md 6.2、14.3
// 生成AI: 全部
// 人間の確認: 未

import { state } from "../room_state.js";

const STATUS_LABELS = { sample: "見本", empty: "空き", planned: "予定", done: "体験済み" };

function createSlotButton(slot) {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = `${slot.label}（${STATUS_LABELS[slot.status]}）${slot.title}`;
  button.addEventListener("click", () => {
    document.dispatchEvent(new CustomEvent("slot:open", { detail: { slotId: slot.id } }));
  });
  return button;
}

function drawSlots() {
  const list = document.createElement("div");
  list.append(...state.data.slots.map(createSlotButton));
  document.querySelector("#stage").replaceChildren(list);
}

export function setupDrawSlots() {
  document.addEventListener("room:loaded", drawSlots);
}
