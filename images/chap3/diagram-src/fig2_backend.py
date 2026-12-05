from dg import *
c = Canvas(11, 7.6)
c.cluster(0.2, 6.2, 10.6, 1.25, "Xử lý chung cho mọi request")
c.box(0.45, 6.3, 3.3, 0.7, "infrastructure/security, web\n(bộ lọc JWT, CORS)", size=11)
c.box(4.0, 6.3, 3.2, 0.7, "common\n(response, lỗi, i18n, validation)", fill=WHITE, size=11)
c.box(7.45, 6.3, 3.1, 0.7, "config\n(tài liệu OpenAPI)", fill=WHITE, size=11)
c.cluster(0.2, 3.3, 10.6, 2.65, "Module nghiệp vụ (module/*)")
mods = [("auth", "đăng nhập, Google\nOAuth2, refresh token"), ("profile", "hồ sơ người dùng,\nảnh đại diện"),
        ("place", "địa điểm, điểm đến,\nảnh địa điểm"), ("trip", "chuyến đi, thành viên,\nkhảo sát, lịch trình,\ndi chuyển, khóa\nchỉnh sửa (WebSocket)"), ("demo", "dữ liệu demo")]
for i, (n, d) in enumerate(mods):
    c.box(0.45 + i * 2.05, 3.5, 1.9, 1.6, f"{n}\n{d}", size=10.5, fill=BLUE if n != "demo" else GREY)
c.label(5.5, 5.55, "mỗi module theo chuỗi: controller → service → repository → entity", size=10.5, bg=False)
c.cluster(0.2, 0.15, 10.6, 2.85, "Lớp infrastructure (giao diện trung lập + adapter)", dashed=True, fill=WHITE)
infra = [("location/place", "Google\nPlaces"), ("location/route", "Google\nRoutes"), ("mail", "Resend"), ("storage", "Cloudflare\nR2"),
         ("cache", "Redis"), ("realtime", "SSE")]
for i, (n, d) in enumerate(infra):
    c.box(0.4 + i * 1.7, 0.45, 1.55, 1.7, f"{n}\n\n{d}", fill=GREY, size=9.5)
c.label(5.5, 2.6, "module chỉ phụ thuộc giao diện; adapter Places, Routes, Resend, R2 bật/tắt bằng cấu hình", size=10.5, bg=False)
for x in [2.0, 5.5, 9.0]:
    c.arrow((x, 6.2), (x, 5.95))
for x in [2.0, 5.5, 9.0]:
    c.arrow((x, 3.3), (x, 3.0), dashed=True)
c.label(2.55, 5.65, "", bg=False)
c.save("../Fig_3_4_backend_modules.png")
