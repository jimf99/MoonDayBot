# MoonDayBot

A Python Discord bot for learning about International Moon Day and Canadian lunar rover operations.

## Features

- `/moon-day` - Displays the history and goals of International Moon Day.
- `/rover` - Explains Canadian lunar rover architecture and ground-control software.
- `/quiz` - Starts a random four-choice lunar trivia question.

## Setup

1. Create an application and bot at the [Discord Developer Portal](https://discord.com/developers/applications).
2. Enable the `bot` scope and grant:
   - `Send Messages`
   - `Use Slash Commands`
3. Invite the bot to a test server.
4. Install Python dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

5. Configure the token:

```powershell
Copy-Item .env.example .env
```

Replace `DISCORD_BOT_TOKEN` in `.env` with your Discord bot token.

6. Run the bot:

```powershell
python -m dotenv run -- python moon_day_bot.py
```

The `python-dotenv` package is not currently included; PowerShell users can set the environment variable directly:

```powershell
$env:DISCORD_BOT_TOKEN = "your-token"
python moon_day_bot.py
```

## Project knowledge

Reusable bot content lives in `knowledge/`:

- `moon_day.json`
- `rovers.json`
- `quiz.json`

## Mock mission-control demo

Run a fully local simulation of rover telemetry, signal delay, hazard mapping, and command interleaving:

```powershell
python mock_mission_control.py --distance 5 --commands 3 --delay 0 --seed 42
```

The demo uses no Discord, Twitch, network, or external API connections.


<hr>
<hr>

# International Moon Day: History, Policy, and Future Frameworks

**International Moon Day is celebrated annually on July 20th to commemorate the historic Apollo 11 lunar landing in 1969 and to promote sustainable, international lunar exploration under a global United Nations mandate.** Officially declared by the UN General Assembly in 2021, the day serves as a borderless platform to foster public science literacy, advance space law, and bridge collaboration between spacefaring and non-spacefaring nations for the peaceful utilization of Earth’s natural satellite.

---

### Thematic Dimensions & Strategic Pillars

#### 1. Historical Milestone & The UN Mandate
* **The Catalyst (July 20, 1969):** The day directly honors Neil Armstrong and Buzz Aldrin’s touchdown of the Apollo 11 Lunar Module, *Eagle*, at the Sea of Tranquility. This singular feat proved that humanity could transcend its terrestrial boundaries.
* **The UN Resolution:** In December 2021, the United Nations General Assembly officially adopted Resolution 76/76, backing a proposal spearheaded by the Moon Village Association (MVA) and supported by the United Nations Office for Outer Space Affairs (UNOOSA). 
* **The Shift in Mandate:** Unlike the highly nationalistic 20th-century "Space Race," the UN mandate frames the Moon not as a geopolitical prize, but as a shared scientific province. It institutionalizes July 20th as a day to reflect on legal, peaceful, and cooperative governance in outer space.

#### 2. The Future of Lunar Exploration: Sustainability & Policy
Modern lunar programs are shifting away from "flags and footprints" toward permanent, infrastructure-driven permanence. This brings complex legal and engineering challenges into focus:
* **The Moon Village Concept:** Championed by the MVA, this framework envisions a loose alliance of government space agencies, private entities, and academic bodies pooling resources (e.g., power grids, communication satellites) to build a permanent, open-access lunar community.
* **The Artemis Accords vs. Multilateral Frameworks:** A central pillar of modern policy debate revolves around the Artemis Accords—a U.S.-led bilateral framework aimed at safe, transparent lunar operations—and competing initiatives like the Sino-Russian International Lunar Research Station (ILRS). Navigating these parallel tracks while adhering to the 1967 Outer Space Treaty is critical for preventing conflict.
* **Resource Management at the South Pole:** Modern missions are aggressively targeting the lunar South Pole due to deep, permanently shadowed craters containing billions of tons of water ice. This resource is critical for life support and can be broken down into liquid hydrogen and oxygen to fuel deep-space rockets heading to Mars. International Moon Day highlights the urgent need for legal frameworks regarding resource extraction and "safety zones" on the lunar surface.

#### 3. Global and Educational Impact
* **Democratizing Space Access:** International Moon Day deliberately targets non-spacefaring developing nations, providing a policy and educational stage to ensure they are not excluded from the burgeoning lunar economy.
* **Terrestrial Spinoffs:** Educational outreach emphasizes how solving lunar problems—such as closed-loop water recycling, high-efficiency solar power generation, and radiation-shielding building materials—directly accelerates technological solutions for climate change and resource scarcity on Earth.

---

### Global Observance Framework

International Moon Day is coordinated through a decentralized network of global events, bridging grassroots science communication with high-level policy summits:

* **Global Space Agency Alignment:** Major entities like NASA, ESA (European Space Agency), JAXA (Japan), and ISRO (India) leverage the day to release key mission milestones, update progress on the Artemis or ILRS architectures, and host live-streamed technical panels with astronauts and aerospace engineers.
* **Planetarium & Museum Mobilization:** Hundreds of science centers worldwide host "Lunar Nights," featuring telescope viewings, interactive moon-mapping workshops, and public lectures on lunar geology.
* **The MVA Global Network:** The Moon Village Association coordinates dedicated national coordinators in dozens of countries, facilitating youth hackathons, space law moots, and crowd-sourced design competitions focused on creating sustainable lunar habits.
* **Digital Advocacy & Open Science:** Educational toolkits, open-access space engineering research papers, and citizen science datasets are shared globally online to lower the barrier of entry for aspiring space professionals worldwide.

<hr><hr>

<h2>Canadian Lunar Rover Fleet </h2>
https://www.asc-csa.gc.ca/eng/rovers/rover-fleet/

Harold's Ideas
https://www.twitch.tv/videos/2918111050?t=01h26m22s

