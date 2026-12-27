
const button = document.getElementById("generateBtn");
const result = document.getElementById("result");
const difficulty = document.getElementById("difficulty");
const championToggle = document.getElementById("championToggle");

const version = "16.24.1";
const base = `https://ddragon.leagueoflegends.com/cdn/${version}`;

const dataPromise = Promise.all([
    fetch(`${base}/data/en_US/champion.json`).then(r => r.json()),
    fetch(`${base}/data/en_US/runesReforged.json`).then(r => r.json())
]);

function findRune(name, trees) {
    for (const tree of trees) {
        if (tree.name === name) {
            return {
                name: tree.name,
                icon: tree.icon,
                isTree: true
            };
        }

        for (const slot of tree.slots) {
            for (const rune of slot.runes) {
                if (rune.name === name) {
                    return {
                        name: rune.name,
                        icon: rune.icon
                    };
                }
            }
        }
    }

    return { name, icon: null };
}

function addImage(parent, url, className, alt) {
    if (!url) return;

    const img = document.createElement("img");
    img.src = url;
    img.alt = alt;
    img.className = className;

    parent.appendChild(img);
}

function createRuneRow(name, trees, size = "normal") {
    const row = document.createElement("div");
    row.className = `rune-row ${size}`;

    const rune = findRune(name, trees);

    if (rune.icon) {
        addImage(
            row,
            `https://ddragon.leagueoflegends.com/cdn/img/${rune.icon}`,
            "rune-icon",
            name
        );
    }

    const label = document.createElement("span");
    label.textContent = name;
    row.appendChild(label);

    return row;
}

function createSection(title, names, trees, size = "normal") {
    if (!names || names.length === 0) return null;

    const section = document.createElement("section");
    section.className = "rune-section";

    const heading = document.createElement("h3");
    heading.textContent = title;
    section.appendChild(heading);

    const list = document.createElement("div");
    list.className = "rune-list";

    names.forEach(name => {
        list.appendChild(createRuneRow(name, trees, size));
    });

    section.appendChild(list);
    return section;
}

const shardIcons = {
    "Adaptive Force": "StatModsAdaptiveForceIcon.png",
    "Attack Speed": "StatModsAttackSpeedIcon.png",
    "Ability Haste": "StatModsCDRScalingIcon.png",
    "Movement Speed": "StatModsMovementSpeedIcon.png",
    "Health": "StatModsHealthPlusIcon.png",
    "Tenacity": "StatModsTenacityIcon.png",
    "Scaling Health": "StatModsHealthScalingIcon.png"
};

function showBuild(build, champions, trees) {
    const panel = document.createElement("div");
    panel.className = "build-panel";

    if (build.Champion){
        const champion = Object.values(champions.data)
            .find(item => item.name === build.Champion);

        const championBox = document.createElement("div");
        championBox.className = "champion-box";

        if (champion) {
            addImage(
                championBox,
                `${base}/img/champion/${champion.image.full}`,
                "champion-image",
                build.Champion
            );
        }

        const championName = document.createElement("h2");
        championName.textContent = build.Champion;
        championBox.appendChild(championName);

        const championLabel = document.createElement("p");
        championLabel.textContent = "CHAMPION";
        championBox.appendChild(championLabel);

        panel.appendChild(championBox);
    }

    // Runes on the right
    const runeContent = document.createElement("div");
    runeContent.className = "rune-content";


    const primary = document.createElement("div");
    primary.className = "rune-column";

    if (build["Rune Tree"]) {
        primary.appendChild(
            createRuneRow(build["Rune Tree"], trees, "tree")
        );
    }

    if (build["Keystone"]) {
        primary.appendChild(
            createSection("KEYSTONE", [build["Keystone"]], trees)
        );
    }

    if (build["Primary Runes"]) {
        primary.appendChild(
            createSection("PRIMARY RUNES", build["Primary Runes"], trees)
        );
    }

    const secondary = document.createElement("div");
    secondary.className = "rune-column";

    if (build["Secondery Rune Tree"]) {
        secondary.appendChild(
            createRuneRow(build["Secondery Rune Tree"], trees, "tree")
        );
    }

    if (build["Secondery Runes"]) {
        secondary.appendChild(
            createSection("SECONDARY RUNES", build["Secondery Runes"], trees)
        );
    }

    const runeColumns = document.createElement("div");
    runeColumns.className = "rune-columns";
    runeColumns.append(primary, secondary);
    
    runeContent.appendChild(runeColumns);

    if (!build["Secondery Rune Tree"] && !build["Secondery Runes"]) {
    runeColumns.classList.add("single-column");
}


    if (build["Stat Shard"]) {
        const shardSection = document.createElement("section");
        shardSection.className = "shard-section";

        const heading = document.createElement("h3");
        heading.textContent = "STAT SHARDS";
        shardSection.appendChild(heading);

        const shardList = document.createElement("div");
        shardList.className = "shard-list";

        build["Stat Shard"].forEach(name => {
            const item = document.createElement("div");
            item.className = "shard-item";

            const icon = shardIcons[name];

            if (icon) {
                addImage(
                    item,
                    `https://ddragon.leagueoflegends.com/cdn/img/perk-images/StatMods/${icon}`,
                    "shard-icon",
                    name
                );
            }

            const label = document.createElement("span");
            label.textContent = name;
            item.appendChild(label);

            shardList.appendChild(item);
        });

        shardSection.appendChild(shardList);
        runeContent.appendChild(shardSection);
    }

    panel.appendChild(runeContent);
    result.replaceChildren(panel);
}

button.addEventListener("click", async function () {
    result.textContent = "Generating your build...";

    try {
        const response = await fetch(
            `/generate?difficulty=${difficulty.value}&include_champion=${championToggle.checked}`
        );

    if (!response.ok) {
        const errorData = await response.json();
        result.textContent = errorData.error || "Server error";
        return;
    }

        const build = await response.json();
        const [champions, trees] = await dataPromise;

        showBuild(build, champions, trees);

    } catch (error) {
        result.textContent = error.message;
        console.error(error);
    }
});
