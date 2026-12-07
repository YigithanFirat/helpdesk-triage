class TicketClassifier:
    def __init__(self) -> None:
        self.departments = {
            "network": {"name": "Ağ & Güvenlik", "team": "Ağ Yönetimi Ekibi"},
            "software": {"name": "Kurumsal Uygulamalar", "team": "Yazılım Destek Ekibi"},
            "hardware": {"name": "Donanım", "team": "IT HelpDesk (L1)"},
        }

        # "anahtar kelime": (kategori, ilgi_skoru, aciliyet_skoru)
        self.keywords = {
            "forticlient": ("network", 10, 5),
            "fortinac": ("network", 10, 4),
            "vpn": ("network", 8, 4),
            "internet": ("network", 7, 4),
            "koptu": ("network", 6, 4),
            "wifi": ("network", 7, 3),
            "ağ": ("network", 6, 3),
            "sap": ("software", 10, 4),
            "erp": ("software", 10, 4),
            "yetki": ("software", 8, 3),
            "modül": ("software", 7, 3),
            "rapor": ("software", 5, 2),
            "mavi ekran": ("hardware", 10, 5),
            "açılmıyor": ("hardware", 8, 4),
            "monitör": ("hardware", 6, 2),
            "klavye": ("hardware", 5, 1),
            "yazıcı": ("hardware", 5, 2),
            "toner": ("hardware", 4, 1),
        }

    def analyze(self, text: str) -> tuple[str, str, str]:
        text = text.lower()
        scores = {"network": 0, "software": 0, "hardware": 0}
        urgency_score = 0

        for keyword, (category, match_score, urgency) in self.keywords.items():
            if keyword in text:
                scores[category] += match_score
                urgency_score += urgency

        best_category = max(scores, key=lambda k: scores[k])

        if scores[best_category] == 0:
            return "Genel", "Düşük", "IT HelpDesk (L1)"

        if urgency_score >= 8:
            priority = "Kritik"
        elif urgency_score >= 5:
            priority = "Yüksek"
        elif urgency_score >= 3:
            priority = "Normal"
        else:
            priority = "Düşük"

        dep_info = self.departments[best_category]
        return dep_info["name"], priority, dep_info["team"]
