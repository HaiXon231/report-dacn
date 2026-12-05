from dg import *
def tree(name, title, rows, w, h):
    c = Canvas(w, h)
    c.cluster(0.1, 0.1, w - 0.2, h - 0.2, title, size=13)
    y = h - 0.75
    for depth, text, note in rows:
        c.ax.text(0.4 + depth * 0.45, y, ("└─ " if depth else "") + text, ha="left", va="center",
                  fontsize=11, family="DejaVu Sans Mono", color="#0D1C32", fontweight="bold" if depth == 0 else "normal")
        if note:
            c.ax.text(w * 0.50, y, note, ha="left", va="center", fontsize=10.5, color="#2C4A5C")
        y -= 0.36
    c.save(name)

fe = [(0, "travel-app/src/", ""),
 (1, "app/", "màn hình theo Expo Router (login, trip-overview, …)"),
 (1, "features/", "mã theo tính năng"),
 (2, "auth/ home/ welcome/", "đăng nhập, trang chủ, giới thiệu"),
 (2, "place-search/", "tìm kiếm và chi tiết địa điểm"),
 (2, "trip-core/", "chuyến đi, ứng viên, lịch trình, khóa chỉnh sửa"),
 (2, "realtime/", "nhận tín hiệu SSE, tải lại dữ liệu"),
 (1, "components/", "thành phần giao diện dùng chung"),
 (1, "services/", "api-client, cấu hình API"),
 (1, "hooks/ utils/", "hook và hàm tiện ích"),
 (1, "themes/ i18n/", "màu sắc, đa ngôn ngữ (vi/en)"),
 (1, "assets/", "phông chữ, ảnh dự phòng địa điểm")]
tree("../Fig_3_4_frontend_folders.png", "Cấu trúc thư mục Frontend", fe, 9, 5.2)
be = [(0, "src/main/java/.../project/", ""),
 (1, "common/", "response, lỗi, i18n, validation, persistence"),
 (1, "config/", "cấu hình OpenAPI"),
 (1, "infrastructure/", "adapter dịch vụ ngoài và hạ tầng"),
 (2, "location/{place,route}/", "Google Places, Google Routes"),
 (2, "mail/ storage/", "Resend, Cloudflare R2"),
 (2, "cache/ realtime/", "Redis, kênh SSE"),
 (2, "security/ web/", "JWT, CORS, bộ lọc request"),
 (1, "module/", "các module nghiệp vụ"),
 (2, "auth/ profile/ place/", "mỗi module: controller, dto,"),
 (2, "trip/ demo/", "entity, repository, service, …"),
 (3, "trip/collab/", "WebSocket khóa chỉnh sửa lịch trình"),
 (0, "src/main/resources/", "cấu hình và Flyway migration V1–V17")]
tree("../Fig_3_4_backend_folders.png", "Cấu trúc thư mục Backend", be, 9, 5.55)
