// 全部の部屋で同じ、アバターと矢印の位置（%）。画面と PNG の両方で使う。
// 機能: S4 3ページの骨組み
// 設計: docs/DESIGN.md 7.4
// 生成AI: 全部
// 人間の確認: 未

export const STAGE_LAYOUT = {
  arrow_left: { left: 0, top: 34, width: 4, height: 12 },
  arrow_right: { left: 96, top: 34, width: 4, height: 12 },
  arrow_door: { left: 40, top: 95, width: 20, height: 5 },
  avatar: {
    left: { left: 4, top: 64, width: 12, height: 30 },
    center: { left: 46, top: 64, width: 12, height: 30 },
    right: { left: 86, top: 64, width: 12, height: 30 },
  },
  bubble: {
    left: { left: 3, top: 48, width: 15, height: 15 },
    center: { left: 45, top: 48, width: 15, height: 15 },
    right: { left: 84, top: 48, width: 15, height: 15 },
  },
};
