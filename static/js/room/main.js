// 部屋ページの入り口。全部の部品を1回ずつ準備してから、データを読み込む。
// 機能: S4 3ページの骨組み
// 生成AI: 全部
// 人間の確認: 未

import { showMessage } from "../common/message.js";
import { reloadRoom, state } from "./room_state.js";
import { setupDrawWall } from "./stage/draw_wall.js";
import { setupDrawClock } from "./stage/draw_clock.js";
import { setupKnowledgeBoard } from "./stage/knowledge_board.js";
import { setupMapPins } from "./map_pins.js";
import { setupDrawSlots } from "./stage/draw_slots.js";
import { setupReactionBadge } from "./stage/reaction_badge.js";
import { setupDrawAvatar } from "./stage/draw_avatar.js";
import { setupWallNavigation } from "./stage/wall_navigation.js";
import { setupHighlight } from "./highlight.js";
import { setupLinkPanel } from "./link_panel.js";
import { setupSlotViewer } from "./slot_viewer.js";
import { setupComments } from "./comments.js";
import { setupReactions } from "./reactions.js";
import { setupSlotEditor } from "./slot_editor.js";
import { setupConnectionNotice } from "./connection_notice.js";
import { setupDoorMenu } from "./door_menu.js";
import { setupSettingsPanel } from "./settings_panel.js";
import { setupAvatarPanel } from "./avatar_panel.js";
import { setupExportRoom } from "./export_room.js";
import { setupExportPng } from "./export_png.js";
import { setupSaveThumbnail } from "./save_thumbnail.js";
import { setupExportReply } from "./export_reply.js";
import { setupViewOnly } from "./view_only.js";

function updateHeader() {
  const { room } = state.data;
  document.querySelector("#room-title").textContent = room.title;
  document.querySelector("#room-progress").textContent = `${room.filled_count}/${room.slot_count}`;
}

document.addEventListener("room:loaded", updateHeader);

// 絵を重ねる順番（設計書 7.6）と同じ順に準備する
setupDrawWall();
setupDrawClock();
setupKnowledgeBoard();
setupMapPins();
setupDrawSlots();
setupReactionBadge();
setupDrawAvatar();
setupWallNavigation();
setupHighlight();
setupLinkPanel();
setupSlotViewer();
setupComments();
setupReactions();
setupSlotEditor();
setupConnectionNotice();
setupDoorMenu();
setupSettingsPanel();
setupAvatarPanel();
setupExportRoom();
setupExportPng();
setupSaveThumbnail();
setupExportReply();
setupViewOnly();

try {
  await reloadRoom();
} catch (error) {
  showMessage(error.message, "error");
  throw error;
}
