with open("index.html", "r", encoding="utf-8") as f:
    src = f.read()

inline_block = """      <!-- Khung gắn & cập nhật Gemini API Key trực tiếp ngay tại trang -->
      <div class="p-3 rounded-xl bg-slate-950/90 border border-amber-500/30 space-y-2">
        <div class="flex items-center justify-between gap-2 flex-wrap">
          <span class="text-xs font-bold text-amber-300">🔑 Cấu hình & Cập nhật Gemini API Key</span>
          <div class="flex items-center gap-2">
            <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener" class="text-[11px] text-sky-400 underline">Lấy Key AI Studio ↗</a>
            <button type="button" onclick="openAccountModal()" class="text-[11px] text-amber-300 underline">Cài đặt nâng cao</button>
          </div>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-12 gap-2">
          <input id="inline-gemini-key" type="password" oninput="syncKeyFromInline(this.value)" placeholder="Dán hoặc cập nhật Gemini API Key (AIzaSy... / AQ....)" class="sm:col-span-6 px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-xs text-white focus:border-amber-400 outline-none">
          <select id="inline-gemini-model" onchange="syncModelFromInline(this.value)" class="sm:col-span-3 px-2.5 py-2 rounded-xl bg-slate-900 border border-slate-700 text-xs text-white outline-none">
            <option value="gemini-3.5-flash-lite" selected>gemini-3.5-flash-lite</option>
            <option value="gemini-3.5-flash">gemini-3.5-flash</option>
            <option value="gemini-3.5-pro">gemini-3.5-pro</option>
          </select>
          <button type="button" onclick="saveAndTestInlineKey()" class="sm:col-span-3 py-2 px-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-xs font-extrabold text-white">
            Lưu & Kiểm tra Key
          </button>
        </div>
        <p id="inline-key-status" class="text-[11px] text-slate-300">Nhập Key và bấm "Lưu & Kiểm tra Key" để kích hoạt Gemini.</p>
      </div>
"""

assert inline_block in src, "inline_block not found"
updated = src.replace(inline_block, "")

# Also make sure initAccountUI does not fail when inline elements are removed
old_toast_no_key = "showToast('Chưa có API Key để Gemini đọc ảnh — dán Key ở khung trên hoặc bấm góc trên!');"
new_toast_no_key = "showToast('Chưa có API Key để Gemini đọc ảnh — bấm nút Gắn / Đổi Key ở góc trên!');"
updated = updated.replace(old_toast_no_key, new_toast_no_key)

old_toast_no_key_2 = "showToast('Chưa có API Key — dán Key ở khung trên hoặc bấm góc trên!');"
new_toast_no_key_2 = "showToast('Chưa có API Key — bấm nút Gắn / Đổi Key ở góc trên!');"
updated = updated.replace(old_toast_no_key_2, new_toast_no_key_2)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(updated)

print("Updated index.html successfully. Bytes:", len(updated.encode("utf-8")), "Lines:", len(updated.splitlines()))