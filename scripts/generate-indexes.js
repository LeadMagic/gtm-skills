#!/usr/bin/env node
/**
 * generate-indexes.js — regenerate README, AGENTS.md, CLAUDE.md,
 * taxonomy.csv, and Claude plugin metadata from actual marketplace-discoverable
 * skills on disk.
 */

const fs = require("node:fs");
const path = require("node:path");

const ROOT = path.join(__dirname, "..");
const SKILLS_DIR = path.join(ROOT, "skills");
const PLUGIN_DIR = path.join(ROOT, ".claude-plugin");
const VERSION = JSON.parse(
  fs.readFileSync(path.join(ROOT, "package.json"), "utf8"),
).version;

// Human-facing category guide for references/skill-index-master.md (generated).
const CATEGORY_GUIDE = {
  abm: {
    title: "Account-Based Marketing",
    blurb: "Tiered ABM plays, gifting, multi-thread orchestration.",
    start: "abm-strategy",
  },
  analytics: {
    title: "Analytics & Measurement",
    blurb: "Attribution, experiments, GTM metrics, tracking plans.",
    start: "gtm-metrics",
  },
  automation: {
    title: "Automation & Integrations",
    blurb: "Clay, n8n, CRM setup, enrichment waterfalls.",
    start: "clay-automation",
  },
  "content-seo": {
    title: "Content & SEO",
    blurb: "SEO strategy, technical audits, pillars, pSEO, AEO, citations.",
    start: "seo-strategy",
  },
  creative: {
    title: "Creative & AI Content",
    blurb: "Vibe marketing, AI content/video, copywriting, growth hacks.",
    start: "vibe-marketing",
  },
  "customer-success": {
    title: "Customer Success",
    blurb: "Onboarding, CS playbooks, SLAs, headless support.",
    start: "customer-onboarding",
  },
  "demand-gen": {
    title: "Demand Generation",
    blurb: "Webinars, podcasts, paid social, syndication.",
    start: "webinar-strategy",
  },
  design: {
    title: "Design & Collateral",
    blurb: "Pitch decks, battlecards, ROI calculators, brand systems.",
    start: "pitch-deck-builder",
  },
  events: {
    title: "Events & Field",
    blurb: "Conferences, field marketing, event-driven outreach.",
    start: "conference-strategy",
  },
  foundation: {
    title: "Foundation & ICP",
    blurb: "Context bootstrap, ICP, positioning, pricing, master router.",
    start: "using-gtm-skills",
  },
  "founder-led": {
    title: "Founder-Led GTM",
    blurb: "Fundraising, hiring, legal, founder sales, solo GTM.",
    start: "solo-founder-gtm",
  },
  "gtm-ops": {
    title: "GTM Operations",
    blurb: "RevOps stack, spend, PM/RACI, campaign governance.",
    start: "gtm-operations",
  },
  growth: {
    title: "Growth & Expansion",
    blurb: "Referrals, expansion, churn prevention, reviews.",
    start: "expansion-selling",
  },
  inbound: {
    title: "Inbound & PLG-adjacent",
    blurb:
      "Content marketing, triage, landing pages, LinkedIn algorithm + Live, Sales Navigator, social selling, visitor ID.",
    start: "linkedin-algorithm",
  },
  leadmagic: {
    title: "LeadMagic Product",
    blurb: "CLI, MCP, waterfall, bulk enrichment integrations.",
    start: "leadmagic-waterfall",
  },
  "management-leadership": {
    title: "Leadership & Coaching",
    blurb: "GTM leadership, coaching, onboarding, exec comp.",
    start: "gtm-leadership",
  },
  lifecycle: {
    title: "Lifecycle Marketing",
    blurb: "MQL nurture, onboarding drips, churn, re-engagement.",
    start: "mql-nurture",
  },
  outbound: {
    title: "Outbound",
    blurb: "Cold email, calling, deliverability, domains, replies.",
    start: "cold-email-strategy",
  },
  partnerships: {
    title: "Partnerships",
    blurb: "Co-marketing, integrations, partner strategy.",
    start: "partnership-strategy",
  },
  "product-led-growth": {
    title: "Product-Led Growth",
    blurb: "PLG strategy, freemium optimization, developer GTM.",
    start: "plg-strategy",
  },
  "product-marketing": {
    title: "Product Marketing & Buyer Insight",
    blurb: "Customer research, buying journeys, and win/loss learning.",
    start: "customer-research",
  },
  prospecting: {
    title: "Prospecting & Data",
    blurb: "Lead finding, enrichment, verification, signals.",
    start: "lead-finding",
  },
  "sales-revops": {
    title: "Sales & RevOps",
    blurb: "Pipeline, demos, deal desk, enablement, objections.",
    start: "pipeline-management",
  },
  "sales-plays": {
    title: "Signal Sales Plays",
    blurb: "Funding, hiring, job change, earnings plays.",
    start: "funding-signal-play",
  },
  tools: {
    title: "GTM Toolkits & Sequencers",
    blurb:
      "Clay, CRM, n8n, analytics, support toolkits; sequencing-toolkit plus Instantly, Smartlead, lemlist, Outreach, Salesloft, HubSpot platform skills.",
    start: "clay-toolkit",
  },
};

function csvEscape(value) {
  const s = String(value ?? "");
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

function parseFrontmatter(filePath) {
  const content = fs.readFileSync(filePath, "utf8");
  if (!content.startsWith("---\n"))
    throw new Error(`${filePath}: missing frontmatter`);
  const end = content.indexOf("\n---\n", 4);
  if (end === -1) throw new Error(`${filePath}: missing closing frontmatter`);
  const fmText = content.slice(4, end);
  const fm = {};
  const lines = fmText.split("\n");
  for (let i = 0; i < lines.length; i++) {
    const m = lines[i].match(/^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$/);
    if (!m) continue;
    const key = m[1];
    let value = m[2].trim();
    if (/^[>|]-?$/.test(value)) {
      const out = [];
      i += 1;
      while (
        i < lines.length &&
        (/^\s+/.test(lines[i]) || lines[i].trim() === "")
      ) {
        out.push(lines[i].trim());
        i += 1;
      }
      i -= 1;
      value = out.join(" ").replace(/\s+/g, " ").trim();
    }
    const quoted = value.match(/^(['"])([\s\S]*)\1$/);
    fm[key] = quoted ? quoted[2] : value;
  }
  return { fm, fmText, content };
}

function parseFrameworks(fmText) {
  const frameworks = [];
  const inline = fmText.match(/^\s*frameworks:\s*\[([^\]]*)\]/m);
  if (inline) {
    for (const item of inline[1].split(",")) {
      const cleaned = item.trim().replace(/^['"]|['"]$/g, "");
      if (cleaned) frameworks.push(cleaned);
    }
    return frameworks;
  }
  // Block list: capture every "    - item" line (mirrors validate-skills.js).
  const block = fmText.match(/^\s{2}frameworks:\s*\n((?:\s{4}-\s+.*\n?)+)/m);
  if (block) {
    for (const line of block[1].split("\n")) {
      const m = line.match(/^\s*-\s*["']?(.+?)["']?\s*$/);
      if (m) frameworks.push(m[1].trim());
    }
  }
  return frameworks.filter(Boolean);
}

function discoverSkills() {
  const skills = [];
  const missed = [];
  for (const catEntry of fs.readdirSync(SKILLS_DIR, { withFileTypes: true })) {
    if (!catEntry.isDirectory() || catEntry.name.startsWith("_")) continue;
    const category = catEntry.name;
    const categoryDir = path.join(SKILLS_DIR, category);
    for (const skillEntry of fs.readdirSync(categoryDir, {
      withFileTypes: true,
    })) {
      if (!skillEntry.isDirectory() || skillEntry.name.startsWith("_"))
        continue;
      const skillFile = path.join(categoryDir, skillEntry.name, "SKILL.md");
      if (fs.existsSync(skillFile)) {
        const { fm, fmText } = parseFrontmatter(skillFile);
        skills.push({
          slug: skillEntry.name,
          name: fm.name || skillEntry.name,
          category,
          description: fm.description || "",
          compatibility: fm.compatibility || "",
          priority: fm.priority || "medium",
          frameworks: parseFrameworks(fmText),
          path: path.relative(ROOT, skillFile).replace(/\\/g, "/"),
        });
      } else {
        // Flat layout only: any SKILL.md nested deeper than skills/<category>/<skill>/ is a layout error.
        const nestedBase = path.join(categoryDir, skillEntry.name);
        for (const deep of fs.readdirSync(nestedBase, {
          withFileTypes: true,
        })) {
          if (!deep.isDirectory() || deep.name.startsWith("_")) continue;
          const deepFile = path.join(nestedBase, deep.name, "SKILL.md");
          if (fs.existsSync(deepFile))
            missed.push(path.relative(ROOT, deepFile).replace(/\\/g, "/"));
        }
      }
    }
  }
  if (missed.length)
    throw new Error(
      `Non-marketplace-discoverable skills:\n${missed.join("\n")}`,
    );
  return skills.sort(
    (a, b) =>
      a.category.localeCompare(b.category) || a.slug.localeCompare(b.slug),
  );
}

function discoverPackageFiles() {
  const files = [];
  const visit = (directory) => {
    for (const entry of fs.readdirSync(directory, { withFileTypes: true })) {
      if (entry.name === ".DS_Store" || entry.name === "__pycache__") continue;
      const absolute = path.join(directory, entry.name);
      if (entry.isDirectory()) visit(absolute);
      else if (entry.isFile() && !entry.name.endsWith(".pyc")) files.push(absolute);
    }
  };
  visit(SKILLS_DIR);
  return files.sort();
}

function packageFileKind(filePath) {
  const relativeParts = path.relative(SKILLS_DIR, filePath).split(path.sep);
  if (path.basename(filePath) === "SKILL.md") return "entrypoints";
  for (const kind of ["references", "templates", "scripts", "assets"])
    if (relativeParts.slice(2).includes(kind)) return kind;
  return "other";
}

function truncate(s, n) {
  const text = String(s || "")
    .replace(/\s+/g, " ")
    .trim();
  return text.length <= n ? text : `${text.slice(0, n - 1).trimEnd()}…`;
}

function buildSkillIndexMaster(total, categories, byCategory, expertCount) {
  let out = `# GTM Skills — Master Skill Index\n\n`;
  out += `One-page map of **${total} skills** across **${categories.length} categories**. Load \`foundation/using-gtm-skills\` first for patterns and workflows.\n\n`;
  out += `**Master router:** \`skills/foundation/using-gtm-skills/SKILL.md\`\n\n`;
  out += `## Cross-repo indexes\n\n`;
  out += `| Index | Path | Use when |\n|---|---|---|\n`;
  out += `| Expert catalog | \`references/experts.md\` | Named practitioner lookup (${expertCount} entries) |\n`;
  out += `| Outbound experts | \`references/gtm-experts-outbound-index.md\` | Cold email + discovery routing |\n`;
  out += `| Cold calling experts | \`references/cold-calling-experts-index.md\` | Phone-first outbound |\n`;
  out += `| Automation playbooks | \`references/automation-playbook-index.md\` | Clay, n8n, sequencing, LeadMagic (38 playbooks) |\n`;
  out += `| Lifecycle router | \`references/lifecycle-skill-index.md\` | Stage-based skill selection |\n`;
  out += `| Lifecycle stages | \`references/gtm-lifecycle-stages.md\` | Canonical 7-stage definitions |\n`;
  out += `| GTM ops router | \`skills/gtm-ops/gtm-operations/references/gtm-ops-skill-index.md\` | RevOps + spend cluster |\n`;
  out += `| Pitfalls catalog | \`references/pitfalls-index.md\` | Cross-skill mistake patterns |\n`;
  out += `| GTM glossary | \`references/gtm-glossary.md\` | Shared terminology |\n`;
  out += `| SaaS metrics ref | \`references/saas-metrics-reference.md\` | Benchmark formulas |\n`;
  out += `| SEO playbook | \`references/seo-strategy-playbook.md\` | Product-led SEO stack |\n\n`;
  out += `## Categories (${categories.length})\n\n`;
  for (const cat of categories) {
    const guide = CATEGORY_GUIDE[cat] || {
      title: cat,
      blurb: "",
      start: byCategory[cat][0]?.slug || cat,
    };
    const n = byCategory[cat].length;
    out += `### ${guide.title} (\`${cat}/\`) — ${n} skills\n\n`;
    out += `${guide.blurb} **Start skill:** \`${guide.start}\`\n\n`;
    out += `| Skill | One-line |\n|---|---|\n`;
    for (const s of byCategory[cat]) {
      out += `| \`${s.slug}\` | ${truncate(s.description, 90)} |\n`;
    }
    out += "\n";
  }
  return out;
}

function parseExpertsCatalog() {
  const expertsFile = path.join(ROOT, "references", "experts.md");
  if (!fs.existsSync(expertsFile)) return [];
  const content = fs.readFileSync(expertsFile, "utf8");
  const experts = [];
  // Expert entries are H3 headers shaped "### Name — Affiliation (Org)".
  for (const m of content.matchAll(/^### ([^\n]+)$/gm)) {
    const name = m[1]
      .split(" — ")[0]
      .replace(/\s*\([^)]*\)\s*$/, "")
      .trim();
    if (name && !experts.includes(name)) experts.push(name);
  }
  return experts;
}

function expertMatcher(expert) {
  const escaped = expert.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  // Word-boundary match so "Bench" does not match "Benchmarks".
  return new RegExp(`(^|[^A-Za-z])${escaped}($|[^A-Za-z])`);
}

function buildAuthorityCatalog(skills, authorityCounts, limit = 24) {
  const experts = parseExpertsCatalog().map((name) => ({
    name,
    re: expertMatcher(name),
  }));
  const catalog = new Map();
  // Aggregate per expert: distinct skills whose frameworks cite the expert by name.
  for (const { name, re } of experts) {
    const count = skills.filter((s) =>
      s.frameworks.some((f) => re.test(f)),
    ).length;
    if (count > 0) catalog.set(name, count);
  }
  // Fill remaining capacity with top non-expert framework strings.
  const ranked = [...authorityCounts.entries()].sort(
    (a, b) => b[1] - a[1] || a[0].localeCompare(b[0]),
  );
  for (const [authority, count] of ranked) {
    if (catalog.size >= limit) break;
    if (catalog.has(authority)) continue;
    if (experts.some(({ re }) => re.test(authority))) continue;
    catalog.set(authority, count);
  }
  return [...catalog.entries()]
    .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
    .slice(0, limit);
}

const skills = discoverSkills();
const total = skills.length;
const byCategory = {};
for (const s of skills) {
  if (!byCategory[s.category]) byCategory[s.category] = [];
  byCategory[s.category].push(s);
}
const categories = Object.keys(byCategory).sort();
const packageFiles = discoverPackageFiles();
const packageFileCounts = Object.fromEntries(
  ["entrypoints", "references", "templates", "scripts", "assets", "other"].map(
    (kind) => [kind, packageFiles.filter((file) => packageFileKind(file) === kind).length],
  ),
);
const generatedSharedReferences = packageFiles.filter(
  (file) =>
    packageFileKind(file) === "references" &&
    fs.readFileSync(file, "utf8").startsWith("<!-- AUTO-GENERATED shared reference: "),
).length;
const domainScriptCount = packageFiles.filter(
  (file) =>
    packageFileKind(file) === "scripts" &&
    path.basename(file).endsWith(".py") &&
    path.basename(file) !== "check-output.py" &&
    !file.includes(`${path.sep}fixtures${path.sep}`),
).length;
const goldenFixtureSkillsCount = new Set(
  packageFiles
    .filter((file) => file.includes(`${path.sep}scripts${path.sep}fixtures${path.sep}`))
    .map((file) => path.relative(SKILLS_DIR, file).split(path.sep).slice(0, 2).join("/")),
).size;

const authorityCounts = new Map();
for (const s of skills) {
  for (const framework of s.frameworks) {
    const normalized = framework.replace(/\s+/g, " ").trim();
    if (!normalized || normalized === "[]") continue;
    authorityCounts.set(normalized, (authorityCounts.get(normalized) || 0) + 1);
  }
}
const topAuthorities = [...authorityCounts.entries()]
  .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
  .slice(0, 30);
const authorityCatalog = buildAuthorityCatalog(skills, authorityCounts, 24);
const frameworkAssignments = skills.reduce(
  (sum, skill) => sum + skill.frameworks.length,
  0,
);
const expertCount = parseExpertsCatalog().length;

const taxonomy = ["slug,name,category,path,description,priority,compatibility"];
for (const s of skills)
  taxonomy.push(
    [
      s.slug,
      s.name,
      s.category,
      s.path,
      s.description,
      s.priority,
      s.compatibility,
    ]
      .map(csvEscape)
      .join(","),
  );
fs.writeFileSync(path.join(ROOT, "taxonomy.csv"), `${taxonomy.join("\n")}\n`);
fs.writeFileSync(
  path.join(ROOT, "references", "skill-index-master.md"),
  buildSkillIndexMaster(total, categories, byCategory, expertCount),
);

let claude = `# GTM Skills

${total} production go-to-market skills for Claude-compatible agents. Skills are self-contained folders with instructions, scripts, references, templates, assets, and metadata that agents load through progressive disclosure.

## Install

\`/plugin marketplace add LeadMagic/gtm-skills\` then \`/plugin install gtm-skills@gtm-skills\`. Portable Agent Skills install: \`gh skill install LeadMagic/gtm-skills --all --agent claude-code --scope user\`.

## Operating Model

- Discovery loads skill name + description.
- Activation loads SKILL.md.
- Execution loads references/, templates/, scripts/, and assets/ on demand.
- Use the narrowest skill that matches the task; chain skills for full GTM workflows.
- Verify integrity with \`skills.lock\` when installing from source.
- Apply docs/SOURCE_STANDARDS.md: named public authorities, primary docs, and no placeholder framework labels.
- Use docs/QUALITY_BAR.md to understand the quality bar every skill in this repo must meet.

## Top Authority Signals

`;
for (const [authority, count] of topAuthorities.slice(0, 12))
  claude += `- ${authority} (${count} skills)\n`;
claude += `\n## Skills Index\n\n`;
for (const cat of categories) {
  claude += `### ${cat} (${byCategory[cat].length})\n`;
  for (const s of byCategory[cat])
    claude += `- **${s.slug}** — ${truncate(s.description, 180)}\n`;
  claude += "\n";
}
fs.writeFileSync(path.join(ROOT, "CLAUDE.md"), claude);

let agents = `# gtm-skills — Agent Skills Index\n\n${total} production GTM skills for AI agents. This repository follows the Agent Skills open specification: portable skill folders with SKILL.md plus optional scripts/, references/, templates/, and assets/.\n\n`;
agents += `## Install\n\nClaude Code marketplace style:\n\n\`\`\`text\n/plugin marketplace add LeadMagic/gtm-skills\n/plugin install gtm-skills@gtm-skills\n\`\`\`\n\nPortable Agent Skills CLI:\n\n\`\`\`bash\ngh skill install LeadMagic/gtm-skills --all --agent codex --scope user\ngh skill install LeadMagic/gtm-skills foundation/pricing-strategy --agent github-copilot --scope project\n\`\`\`\n\nLocal installer:\n\n\`\`\`bash\n./install.sh --target codex --scope project\n./install.sh --target claude --scope user\n./install.sh --target all --dry-run\n\`\`\`\n\n`;
agents += `## Repository Contract\n\n- Marketplace-visible skills live at \`skills/<category>/<skill>/SKILL.md\`.\n- Support artifacts live inside the skill folder.\n- Generated catalog files come from disk, not hand edits.\n- \`skills.lock\` verifies SHA256 integrity.\n- CI must pass before release.\n\n## Categories\n\n`;
for (const cat of categories)
  agents += `- **${cat}** — ${byCategory[cat].length} skills\n`;
agents += `\n## Quality Standard\n\nEvery skill must be tactical, artifact-first, source-backed, marketplace-discoverable, and clean for a public repository. See docs/SKILL_AUTHORING.md and docs/SOURCE_STANDARDS.md. The public quality bar is tracked in docs/QUALITY_BAR.md.\n`;
fs.writeFileSync(path.join(ROOT, "AGENTS.md"), agents);

function parseInstallerMetadata() {
  const bundlesFile = path.join(ROOT, "scripts", "bundles.json");
  const bundlesData = JSON.parse(fs.readFileSync(bundlesFile, "utf8"));
  const bundles = (bundlesData.bundles || []).map((b) => ({
    name: b.id,
    label: b.label || b.id,
    description: b.description || "",
    skills: b.skills || [],
  }));

  const tuiPath = path.join(ROOT, "scripts", "install-tui.py");
  const tuiText = fs.readFileSync(tuiPath, "utf8");
  const targets = [];
  const targetsMatch = tuiText.match(/TARGETS:\s*tuple\[Target,\s*\.\.\.\]\s*=\s*\(([\s\S]*?)\n\)/);
  if (targetsMatch) {
    for (const m of targetsMatch[1].matchAll(
      /Target\("([^"]+)",\s*"([^"]+)",\s*(?:"([^"]+)"|None),\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)"/g,
    )) {
      targets.push({
        key: m[1],
        label: m[2],
        ghAgent: m[3] || "universal",
        projectPath: m[4],
        userPath: m[5],
        notes: m[6],
      });
    }
  }

  return { bundles, targets };
}

const { bundles: installerBundles, targets: installerTargets } = parseInstallerMetadata();

const categoryRows = categories
  .map(
    (cat) =>
      `| ${cat} | ${byCategory[cat].length} | ${truncate(
        byCategory[cat]
          .map((s) => s.slug)
          .slice(0, 5)
          .join(", "),
        90,
      )} |`,
  )
  .join("\n");
const authorityRows = authorityCatalog
  .map(
    ([authority, count]) => `| ${authority.replace(/\|/g, "/")} | ${count} |`,
  )
  .join("\n");

const targetRows = installerTargets
  .map(
    (t) =>
      `| ${t.label} | \`${t.key}\` | \`${t.projectPath}\` | \`${t.userPath}\` |`,
  )
  .join("\n");

const bundleRows = installerBundles
  .map((b) => {
    const summary = b.description || b.skills.join(", ");
    return `| \`${b.name}\` | ${b.label} | ${b.skills.length} | ${summary} | \`./install.sh --bundle ${b.name}\` |`;
  })
  .join("\n");

const startHere = `## Start Here

| Domain / Goal | Start With | Category / Resource |
|---|---|---|
| Route any GTM task | [using-gtm-skills](skills/foundation/using-gtm-skills/SKILL.md) | \`foundation/\` |
| Bootstrap reusable GTM context | [gtm-context-bootstrap](skills/foundation/gtm-context-bootstrap/SKILL.md) | \`foundation/\` |
| Sales & RevOps execution | [pipeline-management](skills/sales-revops/pipeline-management/SKILL.md) · [meddpicc-qualification](skills/sales-revops/meddpicc-qualification/SKILL.md) | \`sales-revops/\` |
| Marketing & demand generation | [positioning-messaging](skills/foundation/positioning-messaging/SKILL.md) · [webinar-strategy](skills/demand-gen/webinar-strategy/SKILL.md) | \`foundation/\`, \`demand-gen/\` |
| Customer success & retention | [customer-onboarding](skills/customer-success/customer-onboarding/SKILL.md) · [renewal-and-ndr-management](skills/customer-success/renewal-and-ndr-management/SKILL.md) | \`customer-success/\` |
| Outbound & deliverability | [cold-email-strategy](skills/outbound/cold-email-strategy/SKILL.md) · [email-deliverability](skills/outbound/email-deliverability/SKILL.md) | \`outbound/\` |
| Pricing & positioning | [pricing-strategy](skills/foundation/pricing-strategy/SKILL.md) · [usage-based-ai-pricing](skills/foundation/usage-based-ai-pricing/SKILL.md) | \`foundation/\` |
| SEO & AI search (AEO) | [technical-seo-audit](skills/content-seo/technical-seo-audit/SKILL.md) · [aeo-strategy](skills/content-seo/aeo-strategy/SKILL.md) · [ai-visibility-audit](skills/content-seo/ai-visibility-audit/SKILL.md) | \`content-seo/\` |
| SaaS building & PLG | [plg-strategy](skills/product-led-growth/plg-strategy/SKILL.md) · [signup-flow-cro](skills/product-led-growth/signup-flow-cro/SKILL.md) · [vibe-coding](skills/creative/vibe-coding/SKILL.md) | \`product-led-growth/\`, \`creative/\` |
| LinkedIn inbound engine | [linkedin-algorithm](skills/inbound/linkedin-algorithm/SKILL.md) · [linkedin-live-strategy](skills/inbound/linkedin-live-strategy/SKILL.md) · [sales-navigator-prospecting](skills/inbound/sales-navigator-prospecting/SKILL.md) | \`inbound/\` (${byCategory.inbound?.length ?? 0} skills) |
| Named experts & frameworks | [references/experts.md](references/experts.md) | ${expertCount} practitioner entries |

`;

const leadMagicLinks = "[LeadMagic B2B enrichment](https://leadmagic.io?utm_source=github&utm_medium=readme&utm_campaign=gtm-skills&utm_content=readme-intro) · [API documentation](https://leadmagic.io/docs?utm_source=github&utm_medium=readme&utm_campaign=gtm-skills&utm_content=readme-intro) · [Pricing and credits](https://leadmagic.io/pricing?utm_source=github&utm_medium=readme&utm_campaign=gtm-skills&utm_content=readme-intro)";
let readme = `# GTM Agent Skills for Claude Code, Codex, Cursor & GitHub Copilot

<img src="assets/leadmagic.svg" width="64" height="64" alt="LeadMagic logo">

[![skills.sh](https://img.shields.io/badge/skills.sh-LeadMagic%2Fgtm--skills-111111)](https://skills.sh/LeadMagic/gtm-skills) [![Skills](https://img.shields.io/badge/skills-${total}-blue)](skills/) [![Categories](https://img.shields.io/badge/categories-${categories.length}-green)](skills/) [![Release](https://img.shields.io/github/v/release/LeadMagic/gtm-skills)](https://github.com/LeadMagic/gtm-skills/releases) [![CI](https://github.com/LeadMagic/gtm-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/LeadMagic/gtm-skills/actions/workflows/validate.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE) [![Stars](https://img.shields.io/github/stars/LeadMagic/gtm-skills?style=social)](https://github.com/LeadMagic/gtm-skills)

**${total} go-to-market (GTM) agent skills across ${categories.length} categories.** Artifact-first GTM playbooks across sales, marketing, RevOps, AI SEO (AEO), PLG, outbound, customer success, and executive leadership—built for **${installerTargets.length} AI coding agents** including Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Windsurf, Goose, Factory Droid, Kiro CLI, Cline, Roo Code, and Universal \`.agents/skills\`.

Every skill ships a complete 4-file triad: \`SKILL.md\`, source-backed \`references/framework-notes.md\`, fillable \`templates/output-template.md\`, and executable \`scripts/check-output.py\` deliverable validator. Flagship skills also ship **${domainScriptCount} offline Python stdlib calculators/linters**, **${packageFileCounts.assets} structured \`assets/\` files** (CSV/SQL/JSON/YAML), and **${goldenFixtureSkillsCount} Tier-2 golden-fixture semantic validators**, organized into **${installerBundles.length} curated role bundles**. Across the catalog: **${packageFiles.length} packaged skill files**, **${frameworkAssignments} framework/source assignments**, and **${expertCount} named practitioner entries**—generated and verified directly from disk.

${leadMagicLinks}

## Quick Install

### 1. \`npx skills\` (skills.sh — fastest universal install)

\`\`\`bash
# Install the entire catalog or browse interactively
npx skills add LeadMagic/gtm-skills

# Install specific skills to specific coding agents
npx skills add LeadMagic/gtm-skills -s gtm-context-bootstrap,ai-visibility-audit -a claude-code,cursor
\`\`\`

### 2. Claude Code Plugin Marketplace

\`\`\`text
/plugin marketplace add LeadMagic/gtm-skills
/plugin install gtm-skills@gtm-skills
\`\`\`

### 3. GitHub CLI (\`gh skill\`)

\`\`\`bash
# Preview before installing
gh skill preview LeadMagic/gtm-skills foundation/gtm-context-bootstrap

# Install a single skill or the full catalog (pin to a release tag or commit SHA)
gh skill install LeadMagic/gtm-skills foundation/gtm-context-bootstrap --agent codex --scope project
gh skill install LeadMagic/gtm-skills --all --agent codex --scope user --pin <release-tag-or-commit>
\`\`\`

### 4. Local zero-dependency installer (\`./install.sh\`)

\`\`\`bash
gh repo clone LeadMagic/gtm-skills && cd gtm-skills

# Interactive TUI with role/bundle picker & keyword search
./install.sh

# Non-interactive role/bundle install, keyword search, or declarative gtm-skills.json
./install.sh --target cursor,claude --bundle essential --yes
./install.sh --role sdr-outbound --target codex --yes
./install.sh --search seo
./install.sh --init-config > gtm-skills.json && ./install.sh --config gtm-skills.json --yes
\`\`\`

See the [complete install and verification guide](docs/INSTALL.md) for all flags, scopes, custom \`--dir\`, \`--status\`, and \`--uninstall\` workflows.

## Role & Skill Libraries

Generated directly from [\`scripts/bundles.json\`](scripts/bundles.json). Install any role library in one command:

| Bundle / Role | Focus Area | Skills | What's Inside | One-Line Install |
|---|---|---:|---|---|
${bundleRows}

## Progressive-Disclosure Architecture

Agents load only what they need at each stage so context windows stay lean:

\`\`\`mermaid
flowchart LR
  A["1. Discovery<br/>Frontmatter name + description"] --> B["2. Activation<br/>SKILL.md playbook"]
  B --> C["3. Execution<br/>references/framework-notes.md"]
  B --> D["4. Deliverable<br/>templates/output-template.md"]
  D --> E["5. QA Gate<br/>scripts/check-output.py"]
\`\`\`

## Why GTM Skills

| Capability | \`LeadMagic/gtm-skills\` | Generic Prompt Packs |
|---|---|---|
| License | **MIT** (\`Lead Magic Corporation\`) | Often restrictive or unclear |
| Deliverable structure | **4-file artifact-first triad** per skill | Prose-only markdown prompts |
| Output validation | **${total} executable \`check-output.py\` scripts** (${goldenFixtureSkillsCount} Tier-2 golden-fixture validators) | Manual review only |
| Domain calculators & assets | **${domainScriptCount} offline stdlib calculators/linters** + **${packageFileCounts.assets} \`assets/\` files** | Prose-only guesswork |
| Curated role bundles | **${installerBundles.length} curated role bundles** via \`./install.sh --bundle <name>\` | All-or-nothing install |
| Supported agents | **${installerTargets.length} coding agents** + \`.agents/skills\` | Single-tool lock-in |
| Integrity & CI | **SHA-256 \`skills.lock\`** + SHA-pinned CI | No lockfile or verification |
| Runtime telemetry | **Zero** (100% local static files + stdlib) | Varies |

## First-Run Prompts (Copy & Paste)

- **AI Search & GEO Visibility Audit:** \`Use ai-visibility-audit to audit how ChatGPT, Perplexity, and Google AI Overviews cite our brand vs. top 3 competitors, and output a prioritized citation gap plan.\`
- **Outbound & Deliverability Audit:** \`Use email-deliverability and domain-infrastructure to audit our SPF, DKIM, DMARC, and inbox ramp limits for Google Workspace and Microsoft 365.\`
- **CRM Data Hygiene & Routing:** \`Use crm-data-hygiene and lead-to-account-routing to design our deduplication rules, SLA thresholds, and fuzzy L2A matching graph.\`
- **PLG Signup Flow CRO:** \`Use signup-flow-cro to audit our self-serve onboarding funnel, identify friction steps, and propose 3 high-impact A/B tests.\`
- **Annual GTM OKR Planning:** \`Use annual-gtm-okr-planning to build our Q1-Q4 GTM OKR cascade with leading indicators, capacity assumptions, and a quarterly stop list.\`
- **Pricing & Packaging Strategy:** \`Use pricing-strategy and usage-based-ai-pricing to evaluate our tier structure, value metrics, and hybrid seat + usage packaging.\`

## Supported Coding Agents & Tools

All **${installerTargets.length} targets** supported by \`./install.sh\` (plus custom \`--dir /custom/path\`):

| Agent / Tool | \`--target\` key | Project path | User path |
|---|---|---|---|
${targetRows}

${startHere}## Exact Catalog Value

| Inventory | Exact value |
|---|---:|
| Marketplace-discoverable skills | ${total} |
| Categories | ${categories.length} |
| Skill entrypoint files | ${packageFileCounts.entrypoints} |
| Reference files | ${packageFileCounts.references} |
| Template files | ${packageFileCounts.templates} |
| Script files | ${packageFileCounts.scripts} |
| Offline domain calculators/linters | ${domainScriptCount} |
| Tier-2 golden-fixture validator skills | ${goldenFixtureSkillsCount} |
| Asset files | ${packageFileCounts.assets} |
| Curated role bundles | ${installerBundles.length} |
| Other packaged files | ${packageFileCounts.other} |
| Total packaged skill files | ${packageFiles.length} |
| Generated shared-reference copies | ${generatedSharedReferences} |
| Minimum required skill files | ${total * 4} |
| Framework/source assignments | ${frameworkAssignments} |
| Named expert index entries | ${expertCount} |

## Category Map

| Category | Skills | Examples |
|---|---:|---|
${categoryRows}

## Top Authority Catalog

| Authority / Framework | Skills |
|---|---:|\n${authorityRows}

Browse the [expert catalog](references/experts.md), [master skill index](references/skill-index-master.md), and [pitfalls index](references/pitfalls-index.md).

## Security, Integrity & Verification

- **Zero runtime dependencies & zero telemetry:** Static markdown playbooks, templates, and Python/Node stdlib scripts only.
- **SHA-256 lockfile integrity:** \`skills.lock\` inventories and hashes every packaged file across all ${total} skills.
- **Read-only, SHA-pinned CI:** All GitHub Actions workflows enforce \`contents: read\`, \`persist-credentials: false\`, and full 40-char commit SHA action pins.
- **Local verification:**

\`\`\`bash
npm run regenerate
npm run verify
gh skill publish --dry-run
\`\`\`

Expected result: ${total} skills checked, 0 errors, 0 warnings; all ${total} deliverable checkers reject usage errors, unfilled templates, and headings-only skeletons; generated catalogs and \`skills.lock\` are current; installer dry-runs succeed.

## Full Skills Catalog

Expand any category below to browse all **${total} skills** with direct links and descriptions:

`;
for (const cat of categories) {
  readme += `<details>\n<summary><strong>${cat}</strong> (${byCategory[cat].length} skills)</summary>\n\n`;
  for (const s of byCategory[cat])
    readme += `- [${s.slug}](${s.path}) — ${truncate(s.description, 220)}\n`;
  readme += `\n</details>\n\n`;
}
readme += `## FAQ

**Do these skills require API keys or external packages?**
No. Every skill is a self-contained folder of Markdown playbooks, templates, and Python 3 stdlib QA scripts with zero runtime dependencies and zero telemetry.

**Can I install only the skills for my role?**
Yes. Use \`./install.sh --bundle <name>\` (or \`--role <name>\`), \`./install.sh --search <keyword>\`, or \`npx skills add LeadMagic/gtm-skills -s <skill>\`.

**How do I keep skills reproducible across a team?**
Commit a \`gtm-skills.json\` config (\`./install.sh --init-config > gtm-skills.json\`) or pin \`gh skill install ... --pin <tag-or-sha>\`, and verify integrity against \`skills.lock\`.

## Contributing & Governance

- [CONTRIBUTING.md](CONTRIBUTING.md) — Pull request workflow, skill review checklist, and attribution rules
- [SECURITY.md](SECURITY.md) — Vulnerability reporting and security posture
- [docs/SKILL_AUTHORING.md](docs/SKILL_AUTHORING.md) — Authoring standards, structure, and deliverable requirements
- [docs/SOURCE_STANDARDS.md](docs/SOURCE_STANDARDS.md) — Named authority and primary-source citation rules
- [docs/QUALITY_BAR.md](docs/QUALITY_BAR.md) — Public quality bar across all ${total} skills
- [docs/INSTALL.md](docs/INSTALL.md) — Full installation, bundle, config, and verification reference
- [docs/LEGAL_AND_COMPLIANCE.md](docs/LEGAL_AND_COMPLIANCE.md) — Entity, licensing, and compliance posture

## LeadMagic Enrichment Integrations

Use [LeadMagic product skills](https://github.com/LeadMagic/leadmagic-skills) for API and enrichment guidance, [n8n workflows](https://github.com/LeadMagic/leadmagic-n8n) for automation, and the [public OpenAPI specification](https://github.com/LeadMagic/leadmagic-openapi) for REST clients.

## License

[MIT license](LICENSE) (Lead Magic Corporation) · [NOTICE](NOTICE) · [Third-party materials and contribution policy](LICENSE-NOTES.md). Reuse is allowed under the MIT license; changes to this repository require maintainer review.
`;
fs.writeFileSync(path.join(ROOT, "README.md"), readme);

fs.mkdirSync(PLUGIN_DIR, { recursive: true });
const plugin = {
  name: "gtm-skills",
  displayName: "GTM Skills",
  version: VERSION,
  description: `${total} production go-to-market skills for AI agents across ${categories.length} categories.`,
  author: { name: "jesse" },
  license: "MIT",
  homepage: "https://github.com/LeadMagic/gtm-skills",
  repository: "https://github.com/LeadMagic/gtm-skills",
  skills: ["./skills"],
  defaultEnabled: true,
};
fs.writeFileSync(
  path.join(PLUGIN_DIR, "plugin.json"),
  `${JSON.stringify(plugin, null, 2)}\n`,
);
const marketplace = {
  name: "gtm-skills",
  owner: {
    name: "jesse",
  },
  description: `${total} production go-to-market skills for AI agents. Artifact-first GTM playbooks across ${categories.length} categories.`,
  plugins: [
    {
      name: "gtm-skills",
      source: "./",
      description: `${total} production go-to-market skills for AI agents across ${categories.length} categories.`,
      version: VERSION,
      author: { name: "jesse" },
      homepage: "https://github.com/LeadMagic/gtm-skills",
      license: "MIT",
      keywords: [
        "gtm",
        "sales",
        "marketing",
        "product-marketing",
        "customer-research",
        "win-loss-analysis",
        "revenue-forecasting",
        "outbound",
        "prospecting",
        "revops",
        "claude-code",
        "agent-skills",
      ],
    },
  ],
};
fs.writeFileSync(
  path.join(PLUGIN_DIR, "marketplace.json"),
  `${JSON.stringify(marketplace, null, 2)}\n`,
);

console.log(
  `Generated taxonomy.csv, skill-index-master.md, CLAUDE.md, AGENTS.md, plugin metadata for ${total} skills across ${categories.length} categories.`,
);
