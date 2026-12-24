// 画面の下に短い知らせを出す。
// 機能: S5 通信、エラー表示、編集禁止の判定
// 生成AI: 全部
// 人間の確認: 未

const SHOW_MILLISECONDS = 4000;

let hideTimer = null;

// type は "info"（知らせ）か "error"（失敗）
export function showMessage(text, type = "info") {
  const box = document.querySelector("#message");
  box.textContent = text;
  box.classList.toggle("is-error", type === "error");
  box.hidden = false;
  clearTimeout(hideTimer);
  hideTimer = setTimeout(() => {
    box.hidden = true;
  }, SHOW_MILLISECONDS);
}
