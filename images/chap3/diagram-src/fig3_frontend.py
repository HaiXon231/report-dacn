from dg import *
c = Canvas(11, 7.4)
c.cluster(0.2, 5.65, 10.6, 1.55, "Lớp điều hướng – src/app (Expo Router, mỗi tệp là một màn hình)")
for i, t in enumerate(["(tabs)\ntrips · explore · profile", "Xác thực\nlogin · register\nverify-email · auth/oauth2", "Chuyến đi\ncreate-trip · trip-overview\ntrip-members · trip-survey", "Lịch trình & địa điểm\nactivity-editor · trip-map\nplace-details"]):
    c.box(0.4 + i * 2.62, 5.8, 2.5, 0.95, t, size=10.5)
c.cluster(0.2, 2.75, 10.6, 2.65, "Lớp tính năng – src/features (mã tổ chức theo nghiệp vụ)")
feats = [("auth", "đăng nhập, Google,\nphiên, xác minh\nemail"), ("home", "trang chủ"), ("place-search", "tìm kiếm,\nchi tiết địa điểm"),
         ("trip-core", "chuyến đi, thành viên,\nứng viên, lịch trình,\ndi chuyển, khóa chỉnh\nsửa (WebSocket)"), ("realtime", "nhận tín hiệu SSE,\ntải lại dữ liệu"), ("welcome", "giới thiệu")]
ws = [1.5, 1.2, 1.7, 2.6, 1.6, 1.2]
x = 0.4
for (n, d), w in zip(feats, ws):
    c.box(x, 2.95, w, 1.9, f"{n}\n\n{d}", size=9.8, fill=BLUE if n != "welcome" else GREY)
    x += w + 0.1
c.cluster(0.2, 0.15, 10.6, 2.3, "Lớp dùng chung (src/)", fill=WHITE, dashed=True)
sh = [("components", "button, text-field,\nbottom-sheet, …"), ("services", "api-client,\napi-config, api-types"), ("hooks", "use-resource,\nuse-keyboard-inset"),
      ("themes", "màu, token"), ("i18n", "vi / en"), ("utils", "cn, local-date,\nmedia-url, …")]
for i, (n, d) in enumerate(sh):
    c.box(0.4 + i * 1.75, 0.35, 1.6, 1.35, f"{n}\n\n{d}", fill=GREY, size=9.8)
for xx in [2.0, 5.5, 9.0]:
    c.arrow((xx, 5.65), (xx, 5.4))
    c.arrow((xx, 2.75), (xx, 2.45))
c.save("../Fig_3_4_frontend_structure.png")
