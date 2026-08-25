"use client";

import Image from "next/image";
import type { CSSProperties } from "react";
import { useRef, useState } from "react";
import {
  motion,
  useMotionValue,
  useReducedMotion,
  useScroll,
  useSpring,
  useTransform,
} from "framer-motion";
import {
  ArrowDown,
  ArrowRight,
  ArrowUpRight,
  Check,
  Clipboard,
  FileCode2,
  Menu,
  MousePointer2,
  X,
} from "lucide-react";
import type { SimpleIcon } from "simple-icons";
import {
  siAstro,
  siClaude,
  siCursor,
  siGooglegemini,
  siGithub,
  siJavascript,
  siNextdotjs,
  siNuxt,
  siOpencode,
  siReact,
  siSvelte,
  siTailwindcss,
  siTypescript,
  siVuedotjs,
  siWindsurf,
} from "simple-icons";

const INSTALL_COMMAND = "npx skills add hungson1002/frontend-craft";

const projects = [
  {
    title: "Serein Audio",
    discipline: "Product storytelling",
    sector: "Luxury audio",
    src: "/showcase/serein.png",
    href: "https://github.com/hungson1002/frontend-craft/tree/main/examples/01-serein-audio",
  },
  {
    title: "Artifact Archive",
    discipline: "Interactive archive",
    sector: "Digital museum",
    src: "/showcase/archive.png",
    href: "https://github.com/hungson1002/frontend-craft/tree/main/examples/02-museum-obsolete-tech",
  },
  {
    title: "Kinesis Lab",
    discipline: "Product interaction",
    sector: "Mechanical hardware",
    src: "/showcase/kinesis.png",
    href: "https://github.com/hungson1002/frontend-craft/tree/main/examples/03-kinesis-lab",
  },
  {
    title: "Nord / Island",
    discipline: "Editorial portfolio",
    sector: "Architecture",
    src: "/showcase/nord-island.png",
    href: "https://github.com/hungson1002/frontend-craft/tree/main/examples/04-studio-nord-island",
  },
];

type BrandGlyph = Pick<SimpleIcon, "path" | "hex">;

// OpenAI's original Blossom mark. The remaining marks come from Simple Icons,
// which links every vector back to the product's own brand source.
const openAiBlossom: BrandGlyph = {
  hex: "000000",
  path: "M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z",
};

const agents: Array<{ name: string; icon: BrandGlyph; accent: string; href: string }> = [
  { name: "Codex", icon: openAiBlossom, accent: "#10a37f", href: "https://developers.openai.com/codex/" },
  { name: "Claude Code", icon: siClaude, accent: "#d97757", href: "https://docs.anthropic.com/en/docs/claude-code/getting-started" },
  { name: "Cursor", icon: siCursor, accent: "#7c6df2", href: "https://cursor.com/docs/context/rules" },
  { name: "Gemini CLI", icon: siGooglegemini, accent: "#4285f4", href: "https://github.com/google-gemini/gemini-cli/blob/main/docs/get-started/index.md" },
  { name: "Windsurf", icon: siWindsurf, accent: "#00a88f", href: "https://docs.windsurf.com/" },
  { name: "OpenCode", icon: siOpencode, accent: "#ff642e", href: "https://opencode.ai/docs/skills" },
];

const supportedStack = [
  { name: "Next.js", icon: siNextdotjs },
  { name: "React", icon: siReact },
  { name: "TypeScript", icon: siTypescript },
  { name: "JavaScript", icon: siJavascript },
  { name: "Vue", icon: siVuedotjs },
  { name: "Nuxt", icon: siNuxt },
  { name: "Svelte", icon: siSvelte },
  { name: "Astro", icon: siAstro },
  { name: "Tailwind CSS", icon: siTailwindcss },
];

const changes = [
  {
    number: "01",
    title: "Direction from product truth",
    copy: "Begin with the object, workflow, audience, and decision, not a fashionable visual preset.",
    className: "change-card change-card--lead",
  },
  {
    number: "02",
    title: "Context-aware visual systems",
    copy: "Type, color, material, and image roles inherit their logic from the product being represented.",
    className: "change-card change-card--standard",
  },
  {
    number: "03",
    title: "Responsive composition",
    copy: "Layouts recompose around priority instead of shrinking until labels and controls break.",
    className: "change-card change-card--standard",
  },
  {
    number: "04",
    title: "Accessibility and states",
    copy: "Focus, reduced motion, keyboard paths, loading, and failure states are part of the design.",
    className: "change-card change-card--standard",
  },
  {
    number: "05",
    title: "Rendered visual QA",
    copy: "The browser is the judge. Viewports, overflow, collisions, focus, and content visibility are measured before delivery.",
    className: "change-card change-card--wide",
  },
  {
    number: "06",
    title: "Anti-slop editing",
    copy: "When the first render feels generic, the skill subtracts unsupported effects before adding polish.",
    className: "change-card change-card--compact",
  },
];

const method = [
  ["Inspect", "Find the real task, evidence, constraints, and what must survive."],
  ["Frame", "Choose one composition rule and one visual signature with a reason."],
  ["Build", "Use the project’s own stack, content, and resilient layout primitives."],
  ["Verify", "Render, measure, correct the highest-order defect, and stop."],
];

const ease = [0.22, 1, 0.36, 1] as const;

function Mark() {
  return (
    <span className="brand-mark" aria-hidden="true">
      <Image src="/brand/frontend-craft-mark.svg" alt="" width={42} height={42} />
    </span>
  );
}

function TechIcon({ icon }: { icon: SimpleIcon }) {
  const color = `#${icon.hex}`;
  return (
    <span className="tech-mark">
      <svg aria-hidden="true" viewBox="0 0 24 24" style={{ color }}>
        <path d={icon.path} fill="currentColor" />
      </svg>
    </span>
  );
}

function AgentIcon({ icon }: { icon: BrandGlyph }) {
  return (
    <svg aria-hidden="true" viewBox="0 0 24 24" style={{ color: `#${icon.hex}` }}>
      <path d={icon.path} fill="currentColor" />
    </svg>
  );
}

function GitHubIcon() {
  return (
    <svg className="github-icon" aria-hidden="true" viewBox="0 0 24 24">
      <path d={siGithub.path} fill="currentColor" />
    </svg>
  );
}

function Header() {
  const [open, setOpen] = useState(false);

  return (
    <header className="site-header">
      <div
        className="shell header-shell"
        onPointerMove={(event) => {
          const bounds = event.currentTarget.getBoundingClientRect();
          event.currentTarget.style.setProperty("--liquid-x", `${((event.clientX - bounds.left) / bounds.width) * 100}%`);
          event.currentTarget.style.setProperty("--liquid-y", `${((event.clientY - bounds.top) / bounds.height) * 100}%`);
        }}
        onPointerLeave={(event) => {
          event.currentTarget.style.setProperty("--liquid-x", "74%");
          event.currentTarget.style.setProperty("--liquid-y", "18%");
        }}
      >
        <span className="liquid-orb liquid-orb--one" aria-hidden="true" />
        <span className="liquid-orb liquid-orb--two" aria-hidden="true" />
        <a className="brand" href="#top" aria-label="Frontend Craft home">
          <Mark />
          <span>Frontend Craft</span>
        </a>
        <nav className="desktop-nav" aria-label="Primary navigation">
          <a href="#examples">Demos</a>
          <a href="#method">Method</a>
          <a href="https://github.com/hungson1002/frontend-craft#readme" target="_blank" rel="noopener noreferrer">Docs</a>
          <a className="nav-primary" href="https://github.com/hungson1002/frontend-craft" target="_blank" rel="noopener noreferrer">
            <GitHubIcon /> GitHub
          </a>
        </nav>
        <button className="menu-button" type="button" aria-label="Toggle navigation" aria-expanded={open} onClick={() => setOpen((value) => !value)}>
          {open ? <X size={21} aria-hidden="true" /> : <Menu size={21} aria-hidden="true" />}
        </button>
        {open && (
          <nav className="mobile-nav" aria-label="Mobile navigation">
            <a href="#examples" onClick={() => setOpen(false)}>Demos</a>
            <a href="#method" onClick={() => setOpen(false)}>Method</a>
            <a href="https://github.com/hungson1002/frontend-craft#readme" target="_blank" rel="noopener noreferrer">Docs</a>
            <a href="https://github.com/hungson1002/frontend-craft" target="_blank" rel="noopener noreferrer"><GitHubIcon /> GitHub</a>
          </nav>
        )}
      </div>
    </header>
  );
}

function CopyCommand({ compact = false }: { compact?: boolean }) {
  const [status, setStatus] = useState<"idle" | "copied" | "failed">("idle");

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(INSTALL_COMMAND);
      setStatus("copied");
    } catch {
      setStatus("failed");
    }
    window.setTimeout(() => setStatus("idle"), 1800);
  };

  const label = status === "copied" ? "Copied" : status === "failed" ? "Try again" : "Copy";

  return (
    <button className={`copy-command${compact ? " copy-command--compact" : ""}`} type="button" onClick={copy}>
      <code>{INSTALL_COMMAND}</code>
      <span aria-live="polite">
        {status === "copied" ? <Check size={15} aria-hidden="true" /> : <Clipboard size={15} aria-hidden="true" />}
        {label}
      </span>
    </button>
  );
}

function HeroComposition() {
  const reduce = useReducedMotion();
  const stageRef = useRef<HTMLDivElement>(null);
  const pointerX = useMotionValue(0);
  const pointerY = useMotionValue(0);
  const smoothX = useSpring(pointerX, { stiffness: 105, damping: 22, mass: 0.5 });
  const smoothY = useSpring(pointerY, { stiffness: 105, damping: 22, mass: 0.5 });
  const x = useTransform(smoothX, [-1, 1], [-5, 5]);
  const y = useTransform(smoothY, [-1, 1], [-4, 4]);
  const rotateX = useTransform(smoothY, [-1, 1], [1.6, -1.6]);
  const rotateY = useTransform(smoothX, [-1, 1], [-2.2, 2.2]);
  const { scrollYProgress } = useScroll({ target: stageRef, offset: ["start end", "end start"] });
  const browserY = useTransform(scrollYProgress, [0, 1], [18, -16]);
  const skillY = useTransform(scrollYProgress, [0, 1], [8, -12]);
  const codeY = useTransform(scrollYProgress, [0, 1], [24, -20]);

  return (
    <div
      className="hero-stage"
      ref={stageRef}
      aria-label="Frontend Craft output composed from real project screenshots and skill source"
      onPointerMove={(event) => {
        if (reduce) return;
        const bounds = event.currentTarget.getBoundingClientRect();
        const normalizedX = (event.clientX - bounds.left) / bounds.width;
        const normalizedY = (event.clientY - bounds.top) / bounds.height;
        pointerX.set((normalizedX - 0.5) * 2);
        pointerY.set((normalizedY - 0.5) * 2);
        event.currentTarget.style.setProperty("--spot-x", `${normalizedX * 100}%`);
        event.currentTarget.style.setProperty("--spot-y", `${normalizedY * 100}%`);
        event.currentTarget.style.setProperty("--spot-opacity", "1");
      }}
      onPointerLeave={(event) => {
        pointerX.set(0);
        pointerY.set(0);
        event.currentTarget.style.setProperty("--spot-opacity", "0");
      }}
    >
      <div className="stage-grid" aria-hidden="true" />
      <motion.div className="stage-orbit" style={{ x, y, rotateX, rotateY, transformPerspective: 1200 }}>
        <motion.div className="stage-browser" style={{ y: browserY }} initial={reduce ? false : { rotate: 1.8, scale: 0.975 }} animate={{ rotate: -1.4, scale: 1 }} transition={{ duration: 0.9, ease }}>
          <div className="browser-bar"><span /><span /><span /><b>render / 1440 × 900</b></div>
          <div className="browser-image">
            <Image src="/showcase/serein.png" alt="Rendered Serein Audio example" fill priority sizes="(max-width: 760px) 92vw, 620px" />
            <span className="inspection-frame" aria-hidden="true"><i /></span>
          </div>
        </motion.div>

        <motion.div className="stage-skill" style={{ y: skillY }} initial={reduce ? false : { x: -24, rotate: -3 }} animate={{ x: 0, rotate: 2.5 }} transition={{ duration: 0.82, delay: reduce ? 0 : 0.12, ease }}>
          <div><FileCode2 size={16} aria-hidden="true" /><span>SKILL.md</span></div>
          <strong>Design, build,<br />review, improve.</strong>
          <p>Context first.<br />Render before confidence.</p>
        </motion.div>

        <motion.div className="stage-code" style={{ y: codeY }} initial={reduce ? false : { x: 20, rotate: 2 }} animate={{ x: 0, rotate: -1.8 }} transition={{ duration: 0.86, delay: reduce ? 0 : 0.18, ease }}>
          <div className="code-title"><span /> viewport_probe.js</div>
          <code><i>01</i> inspect(<em>320</em>, <em>390</em>, <em>768</em>)</code>
          <code><i>02</i> measure(<b>"overflow"</b>)</code>
          <code><i>03</i> verify(<b>"focus"</b>, <b>"motion"</b>)</code>
          <p><Check size={13} aria-hidden="true" /> rendered QA passed</p>
        </motion.div>

        <span className="stage-flow stage-flow--input" aria-hidden="true" />
        <span className="stage-flow stage-flow--output" aria-hidden="true" />
        <div className="stage-note"><MousePointer2 size={14} aria-hidden="true" /> Move to inspect</div>
      </motion.div>
    </div>
  );
}

function Hero() {
  const reduce = useReducedMotion();

  return (
    <section className="hero" aria-labelledby="hero-title">
      <div className="shell hero-shell">
        <motion.div className="hero-copy" initial={reduce ? false : { y: 24 }} animate={{ y: 0 }} transition={{ duration: 0.78, ease }}>
          <p className="eyebrow"><span /> Open-source · v1.0</p>
          <h1 id="hero-title">Frontend <em>Craft.</em></h1>
          <p className="hero-deck">A design-and-QA workflow for coding agents, not another UI template.</p>
          <p className="hero-description">Frontend Craft reads the brief and existing code, chooses a product-specific visual direction, builds in the project&rsquo;s own stack, then renders and corrects visible defects before delivery.</p>
          <CopyCommand compact />
          <div className="hero-actions">
            <a className="button button--secondary" href="#examples">See demos <ArrowDown size={16} aria-hidden="true" /></a>
          </div>
          <p className="hero-proof"><Check size={14} aria-hidden="true" /> Built to inspect the render, not defend the draft.</p>
        </motion.div>
        <HeroComposition />
      </div>
    </section>
  );
}

function Compatibility() {
  const ref = useRef<HTMLElement>(null);
  const reduce = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start end", "end start"] });
  const textureY = useTransform(scrollYProgress, [0, 1], reduce ? [0, 0] : [-18, 18]);

  return (
    <section className="compatibility" ref={ref} aria-labelledby="compatibility-title">
      <motion.div className="compatibility-texture" style={{ y: textureY }} aria-hidden="true" />
      <div className="shell compatibility-shell">
        <div className="compatibility-copy">
          <p className="section-label">Portable by design</p>
          <h2 id="compatibility-title">Give your coding agent<br />a stronger <em>design loop.</em></h2>
          <p>Frontend Craft is a portable <code>SKILL.md</code> instruction set. It works best with agents that can inspect a repository, edit frontend files, run the project, and evaluate the rendered page.</p>
          <ul className="compatibility-points">
            <li><Check size={15} aria-hidden="true" /><span>Inspect the brief, product evidence, existing UI, and constraints.</span></li>
            <li><Check size={15} aria-hidden="true" /><span>Build with the project&rsquo;s framework instead of forcing a preset stack.</span></li>
            <li><Check size={15} aria-hidden="true" /><span>Verify responsive geometry, interaction, accessibility, and image sizing.</span></li>
          </ul>
          <a href="#install">View installation <ArrowRight size={16} aria-hidden="true" /></a>
        </div>
        <div className="agent-environment" aria-label="Compatible agents">
          <div className="environment-card environment-card--source">
            <span>frontend-craft</span>
            <strong>One source.<br />Six environments.</strong>
            <small>SKILL.md / portable</small>
          </div>
          <span className="connection-hub" aria-hidden="true"><i /></span>
          <div className="agent-grid">
            {[0, 1, 2].map((row) => (
              <div className="agent-row" key={row}>
                {agents.slice(row * 2, row * 2 + 2).map((agent, index) => (
                  <motion.a
                    href={agent.href}
                    target="_blank"
                    rel="noopener noreferrer"
                    aria-label={`Open ${agent.name} documentation`}
                    className="agent-card"
                    key={agent.name}
                    style={{ "--agent-accent": agent.accent } as CSSProperties}
                    initial={reduce ? false : { y: 14 + row * 4 }}
                    whileInView={{ y: 0 }}
                    viewport={{ once: true, amount: 0.5 }}
                    transition={{ duration: 0.55, delay: reduce ? 0 : (row * 2 + index) * 0.035, ease }}
                  >
                    <span><AgentIcon icon={agent.icon} /></span>
                    <strong>{agent.name}</strong>
                    <ArrowUpRight size={14} aria-hidden="true" />
                  </motion.a>
                ))}
              </div>
            ))}
          </div>
        </div>
        <div className="stack-support">
          <div>
            <span>Frontend stack</span>
            <strong>Keep the tools already in your repository.</strong>
          </div>
          <div className="stack-grid" aria-label="Supported frontend technologies">
            {supportedStack.map((item) => <span className="stack-chip" key={item.name}><TechIcon icon={item.icon} /><span>{item.name}</span></span>)}
          </div>
        </div>
      </div>
    </section>
  );
}

function ProjectCard({ project, index }: { project: (typeof projects)[number]; index: number }) {
  const reduce = useReducedMotion();
  const pointerX = useMotionValue(0);
  const pointerY = useMotionValue(0);
  const rotateX = useSpring(pointerY, { stiffness: 170, damping: 24, mass: 0.35 });
  const rotateY = useSpring(pointerX, { stiffness: 170, damping: 24, mass: 0.35 });

  return (
    <motion.article
      className="project-card"
      initial={reduce ? false : { y: 22 }}
      whileInView={{ y: 0 }}
      viewport={{ once: true, amount: 0.15 }}
      transition={{ duration: 0.64, delay: reduce ? 0 : (index % 2) * 0.06, ease }}
      style={{ rotateX, rotateY, transformPerspective: 1100 }}
      onPointerMove={(event) => {
        if (reduce) return;
        const bounds = event.currentTarget.getBoundingClientRect();
        const x = (event.clientX - bounds.left) / bounds.width;
        const y = (event.clientY - bounds.top) / bounds.height;
        pointerX.set((x - 0.5) * 2.2);
        pointerY.set((0.5 - y) * 1.8);
        event.currentTarget.style.setProperty("--card-x", `${x * 100}%`);
        event.currentTarget.style.setProperty("--card-y", `${y * 100}%`);
        event.currentTarget.style.setProperty("--card-spot-opacity", "1");
      }}
      onPointerLeave={(event) => {
        pointerX.set(0);
        pointerY.set(0);
        event.currentTarget.style.setProperty("--card-spot-opacity", "0");
      }}
    >
      <a href={project.href} target="_blank" rel="noopener noreferrer" aria-label={`View ${project.title} build`}>
        <div className="project-image">
          <Image src={project.src} alt={`${project.title} website screenshot`} fill loading="eager" sizes="(max-width: 760px) 94vw, 580px" />
          <span>0{index + 1}</span>
        </div>
        <div className="project-meta">
          <div><h3>{project.title}</h3><p>{project.discipline} · {project.sector}</p></div>
          <span>View build <ArrowUpRight size={15} aria-hidden="true" /></span>
        </div>
      </a>
    </motion.article>
  );
}

function Examples() {
  const reduce = useReducedMotion();

  return (
    <section className="examples" id="examples" aria-labelledby="examples-title">
      <div className="shell">
        <motion.header className="section-heading" initial={reduce ? false : { y: 18 }} whileInView={{ y: 0 }} viewport={{ once: true, amount: 0.4 }} transition={{ duration: 0.66, ease }}>
          <div>
            <p className="section-label">Built with Frontend Craft</p>
            <h2 id="examples-title">Demos.</h2>
          </div>
          <p>The same method should not produce the same website. Each build inherits its composition, type, material, and interaction from the product it represents.</p>
        </motion.header>
        <div className="project-grid">
          {projects.map((project, index) => <ProjectCard project={project} index={index} key={project.title} />)}
        </div>
      </div>
    </section>
  );
}

function Changes() {
  const reduce = useReducedMotion();
  const [active, setActive] = useState(0);
  const activeItem = changes[active];

  return (
    <section className="changes" aria-labelledby="changes-title">
      <div className="shell">
        <header className="changes-heading">
          <p className="section-label">Not another style preset</p>
          <h2 id="changes-title">What Frontend Craft<br /><em>changes.</em></h2>
          <p>It adds a design-and-review loop to the code an agent already knows how to write.</p>
        </header>
        <div className="change-experience">
          <aside className="change-preview">
            <div className="change-preview__top">
              <span>Live decision model</span>
              <span>{activeItem.number} / 06</span>
            </div>
            <div className={`preview-stage preview-stage--${active + 1}`}>
              <div className="preview-grid" aria-hidden="true" />
              <motion.div
                className="preview-window"
                key={activeItem.number}
                initial={reduce ? false : { opacity: 0, y: 16, rotate: -1.8 }}
                animate={{ opacity: 1, y: 0, rotate: -0.7 }}
                transition={{ duration: 0.45, ease }}
                aria-hidden="true"
              >
                <div className="preview-toolbar"><i /><i /><i /><b>render / verified</b></div>
                <div className="preview-canvas">
                  <span className="preview-block preview-block--a" />
                  <span className="preview-block preview-block--b" />
                  <span className="preview-block preview-block--c" />
                  <span className="preview-line preview-line--one" />
                  <span className="preview-line preview-line--two" />
                  <span className="preview-action" />
                  <span className="preview-focus" />
                  <span className="preview-scan" />
                </div>
              </motion.div>
            </div>
            <div className="change-preview__caption">
              <span>{activeItem.number}</span>
              <div><small>Active principle</small><strong>{activeItem.title}</strong></div>
            </div>
          </aside>
          <div className="change-list">
            {changes.map((item, index) => (
              <button
                className={`change-row${active === index ? " is-active" : ""}`}
                type="button"
                aria-pressed={active === index}
                onPointerEnter={() => setActive(index)}
                onFocus={() => setActive(index)}
                onClick={() => setActive(index)}
                key={item.title}
              >
                <span>{item.number}</span>
                <h3>{item.title}</h3>
                <p>{item.copy}</p>
                <ArrowRight size={18} aria-hidden="true" />
              </button>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}

function Method() {
  return (
    <section className="method" id="method" aria-labelledby="method-title">
      <div className="shell method-shell">
        <div className="method-intro">
          <p className="version-pill"><span /> Current version · 1.0</p>
          <h2 id="method-title">Taste is useful.<br /><em>A repeatable loop is better.</em></h2>
          <p>Frontend Craft keeps creative judgment practical: enough direction to avoid generic output, enough restraint to fit the existing product, and a browser gate before anyone calls it polished.</p>
          <a href="https://github.com/hungson1002/frontend-craft/blob/main/SKILL.md" target="_blank" rel="noopener noreferrer">Read the skill source <ArrowUpRight size={15} aria-hidden="true" /></a>
        </div>
        <ol className="method-list">
          {method.map(([title, copy], index) => (
            <li key={title}>
              <span>0{index + 1}</span>
              <div><h3>{title}</h3><p>{copy}</p></div>
              <ArrowRight size={17} aria-hidden="true" />
            </li>
          ))}
        </ol>
      </div>
    </section>
  );
}

function Install() {
  return (
    <section className="install" id="install" aria-labelledby="install-title">
      <div className="shell install-shell">
        <p className="section-label">One command</p>
        <h2 id="install-title">Bring better judgment<br />into your next <em>build.</em></h2>
        <CopyCommand />
        <div className="install-agents" aria-label="Compatible coding agents">
          {agents.map((agent) => <span key={agent.name}><AgentIcon icon={agent.icon} />{agent.name}</span>)}
        </div>
      </div>
    </section>
  );
}

function Footer() {
  return (
    <footer className="page-footer">
      <div className="shell footer-shell">
        <a className="brand" href="#top"><Mark /><span>Frontend Craft</span></a>
        <nav aria-label="Footer navigation">
          <a href="https://github.com/hungson1002/frontend-craft" target="_blank" rel="noopener noreferrer">GitHub</a>
          <a href="https://github.com/hungson1002/frontend-craft#readme" target="_blank" rel="noopener noreferrer">Documentation</a>
          <a href="https://github.com/hungson1002/frontend-craft/blob/main/LICENSE" target="_blank" rel="noopener noreferrer">MIT License</a>
        </nav>
        <p>Made by Huxon · 2026</p>
      </div>
    </footer>
  );
}

export default function Showcase() {
  const { scrollYProgress } = useScroll();

  return (
    <main id="top">
      <motion.div className="page-progress" style={{ scaleX: scrollYProgress }} aria-hidden="true" />
      <Header />
      <Hero />
      <Compatibility />
      <Examples />
      <Changes />
      <Method />
      <Install />
      <Footer />
    </main>
  );
}
