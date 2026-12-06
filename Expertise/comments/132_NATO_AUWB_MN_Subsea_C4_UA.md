🏷️ ТОПОНОМІЯ ПІДВОДНОГО ШЛЮЗУ UWE (AUWB-MN / MANGROVE):
Шлюз USV: WV-HS-PR + C4: 12-MT-LA ⟺ Донний UUV: CD-EB-DR

ШЛЮЗ [C4: 12-MT-LA] НА НОСІЇ [USV: WV-HS-PR]:
• 1 (C1 Buoy/Pod) — модульний поверхневий шлюз на хвильовому USV (WV).
• 2 (Rank 2 Gateway) — автотрансляція між акустикою та радіомережею.
• M (Clustered Mesh) — міст JANUS (900Hz-60kHz) у повітряний/LEO канал.
• T (Tactical Relay) — крос-середовищний маршрутизатор CUI/ASW.
• L (LPI/LPD Burst) — короткі імпульси замість балакучого IP-трафіку.
• A (AERO Ac:A) — бортовий NPU 40-130 Вт для локального відсіву.

📜 СТЕК НАТО VS АРХІТЕКТУРА UWE C4:
AUWB-MN (Saab MANGROVE, тест Task Force X Arctic 07.2027) спирається на Digital Ocean, FMN, STANAG 4748/ANEP-87 (JANUS, кадр 64 біти) та STANAG 4817/CATL.
• Перетин: ліквідація закритих модемів OEM та єдиний шлюз USV-UUV.
• Прірва «підводного інтернету»: звук у воді (1500 м/с, RTT >13 с на 10 км) вбиває важкі XML/JSON-схеми STANAG 4817, а постійні пінги демаскують човни. В UWE донний UUV спить у режимі нульової емісії, а 6-символьний токен (36-48 біт) лягає рівно в ОДИН 64-бітний пакет JANUS!

⚡ HAL: ISubseaJanusTokenCodec & ICrossMediumAcousticRfGateway.
