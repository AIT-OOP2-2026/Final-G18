// API との通信。
// 機能: S5 通信、エラー表示、編集禁止の判定
// 生成AI: 全部
// 人間の確認: 未

export class ApiRequestError extends Error {
  constructor(message, status, field) {
    super(message);
    this.name = "ApiRequestError";
    this.status = status;
    this.field = field;
  }
}

async function send(method, url, body) {
  const options = { method };
  if (body instanceof FormData) {
    options.body = body;
  } else if (body !== undefined) {
    options.headers = { "Content-Type": "application/json" };
    options.body = JSON.stringify(body);
  }
  try {
    return await fetch(url, options);
  } catch (error) {
    throw new Error("アプリに接続できません。起動しているか確認してください。", { cause: error });
  }
}

// body には、普通のオブジェクトか FormData（ファイルを送るとき）を渡す
export async function requestJson(method, url, body) {
  const response = await send(method, url, body);
  const isJson = (response.headers.get("Content-Type") ?? "").includes("application/json");
  if (!isJson) {
    throw new ApiRequestError(
      "サーバーでエラーが起きました。ターミナルの表示を確認してください。",
      response.status,
    );
  }
  const result = await response.json();
  if (!response.ok) {
    throw new ApiRequestError(result.error, response.status, result.field);
  }
  return result;
}
