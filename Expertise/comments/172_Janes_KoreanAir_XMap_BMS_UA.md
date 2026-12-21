🏷️ КЛАСИФІКАЦІЯ ЗА СТАНДАРТОМ UWE (Unmanned Warfare Engine):
UAV: SH-JM-OR (носій) + C4: BM-SW-OR (система управління X-Map)

• S (Stealth / Low-Observable Horizon) — малопомітний планер для прориву ППО (скошені кілі, гранчастий фюзеляж).
• H (Heavy Tactical Container) — тактичний носій зі змінними носовими відсіками.
• J (Jet / Turbine) — реактивна силова установка для високої дозвукової швидкості.
• M (Modular Nosecone) — швидка заміна бойової частини (WARHEAD) або хибної цілі/РЕБ (IR EMITTER).
• O (OWM / Decoy Doctrine) — гнучке перемикання ролей «ударний дрон / імітатор цілі» без зміни планера.
• R (RF / Mesh C2) — координація рою через бойову систему управління X-Map BMS.

⚡ HAL-КОНТРАКТ (Hardware Abstraction Layer):
IBattleManagement::XMapOrchestrate -> IModularNosecone::BindPayload

Зв'язка Korean Air X-Map BMS та модульного стелс-планера реалізує Закон відокремленої летальності UWE: `IBattleManagement` координує місії в бойовому просторі, а `IModularNosecone` перемикає єдиний планер між ролями `IR EMITTER` та `WARHEAD`.

🟢 ІНЖЕНЕРНИЙ ВИСНОВОК:
Korean Air на K-DEX показала правильну архітектуру: замість окремих літаків під кожну задачу — один інваріантний стелс-носій зі змінними носовими модулями під керуванням єдиної BMS X-Map.
