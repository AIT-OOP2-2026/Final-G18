// トップページの入り口。全部の部品を1回ずつ準備する。
// 機能: S4 3ページの骨組み
// 生成AI: 全部
// 人間の確認: 未

import { setupRoomList } from "./room_list.js";
import { setupSortFilter } from "./sort_filter.js";
import { setupCreateRoom } from "./create_room.js";
import { setupDeleteRoom } from "./delete_room.js";
import { setupImportRoom } from "./import_room.js";
import { setupImportReply } from "./import_reply.js";

setupRoomList();
setupSortFilter();
setupCreateRoom();
setupDeleteRoom();
setupImportRoom();
setupImportReply();
