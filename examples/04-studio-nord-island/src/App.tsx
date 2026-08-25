import { useEffect, useMemo, useRef, useState } from "react";
import {
  AnimatePresence,
  motion,
  useReducedMotion,
  useScroll,
  useSpring,
  useTransform,
} from "framer-motion";
import {
  ArrowDown,
  ArrowUpRight,
  Menu,
  MoveHorizontal,
  Send,
  X,
} from "lucide-react";

const images = {
  hero: "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?auto=format&fit=crop&w=2200&q=88",
  kyoto: "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1800&q=86",
  pavilion: "https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?auto=format&fit=crop&w=1800&q=86",
  linen: "https://images.unsplash.com/photo-1600566753051-f0b89df2dd90?auto=format&fit=crop&w=1800&q=86",
  timber: "https://images.unsplash.com/photo-1600607688969-a5bfcd646154?auto=format&fit=crop&w=1800&q=86",
  reality: "https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?auto=format&fit=crop&w=2000&q=88",
  textureLinen: "https://images.unsplash.com/photo-1615874694520-474822394e73?auto=format&fit=crop&w=1300&q=84",
  textureOak: "https://images.unsplash.com/photo-1600607688960-e095ff83135c?auto=format&fit=crop&w=1300&q=84",
  textureStone: "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=1300&q=84",
};

const projects = [
  { index: "01", name: "Villa Kyoto 01", area: "420 m²", place: "Kyoto, JP", image: images.kyoto },
  { index: "02", name: "The Glass Pavilion", area: "285 m²", place: "Oslo, NO", image: images.pavilion },
  { index: "03", name: "Linen & Concrete", area: "340 m²", place: "Copenhagen, DK", image: images.linen },
  { index: "04", name: "Nordic Timber House", area: "510 m²", place: "Gotland, SE", image: images.timber },
];

const awards = [
  { year: "2026", title: "Awwwards — Site of the Day", studio: "Digital Architecture", image: images.hero },
  { year: "2025", title: "ArchDaily — Best Residential", studio: "Villa Kyoto 01", image: images.kyoto },
  { year: "2025", title: "Dezeen Awards — Shortlist", studio: "The Glass Pavilion", image: images.pavilion },
  { year: "2024", title: "Nordic Design Review", studio: "Practice of the Year", image: images.timber },
];

function formatTime(timeZone: string) {
  return new Intl.DateTimeFormat("en-GB", {
    timeZone,
    hour: "2-digit",
    minute: "2-digit",
    hour12: false,
  }).format(new Date());
}

function useStudioClocks() {
  const read = () => ({ oslo: formatTime("Europe/Oslo"), tokyo: formatTime("Asia/Tokyo") });
  const [times, setTimes] = useState(read);

  useEffect(() => {
    const timer = window.setInterval(() => setTimes(read()), 30_000);
    return () => window.clearInterval(timer);
  }, []);

  return times;
}

function Header() {
  const [hidden, setHidden] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const lastY = useRef(0);
  const times = useStudioClocks();

  useEffect(() => {
    const onScroll = () => {
      const nextY = window.scrollY;
      setHidden(nextY > lastY.current && nextY > 140);
      lastY.current = nextY;
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <motion.header
      className="floating-header"
      style={{ x: "-50%" }}
      animate={{ y: hidden ? -112 : 0 }}
      transition={{ duration: 0.38, ease: [0.22, 1, 0.36, 1] }}
    >
      <a className="wordmark" href="#top" aria-label="Studio Nord Island home">
        NORD <i>/</i> ISLAND
      </a>
      <nav className="desktop-nav" aria-label="Primary navigation">
        <a href="#works">Works</a>
        <a href="#method">Method</a>
        <a href="#studio">Studio</a>
      </nav>
      <div className="clock" aria-label={`Local studio time Oslo ${times.oslo}, Tokyo ${times.tokyo}`}>
        <span>OSLO {times.oslo}</span>
        <span>TOKYO {times.tokyo}</span>
      </div>
      <a className="header-cta" href="#inquiry">
        Start a project <ArrowUpRight size={15} strokeWidth={1.6} />
      </a>
      <button className="menu-button" type="button" onClick={() => setMenuOpen((value) => !value)} aria-expanded={menuOpen} aria-label="Toggle menu">
        {menuOpen ? <X size={19} /> : <Menu size={19} />}
      </button>
      <AnimatePresence>
        {menuOpen && (
          <motion.nav className="mobile-nav" initial={{ opacity: 0, y: -8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }}>
            <a href="#works" onClick={() => setMenuOpen(false)}>Selected works</a>
            <a href="#method" onClick={() => setMenuOpen(false)}>Method</a>
            <a href="#studio" onClick={() => setMenuOpen(false)}>Studio index</a>
            <a href="#inquiry" onClick={() => setMenuOpen(false)}>Consultation</a>
          </motion.nav>
        )}
      </AnimatePresence>
    </motion.header>
  );
}

function ScrollSeal() {
  return (
    <a className="scroll-seal" href="#works" aria-label="Scroll to selected works">
      <svg viewBox="0 0 120 120" aria-hidden="true">
        <defs>
          <path id="seal-path" d="M60,60 m-43,0 a43,43 0 1,1 86,0 a43,43 0 1,1 -86,0" />
        </defs>
        <text><textPath href="#seal-path">• SCROLL TO EXPLORE ARCHITECTURE • </textPath></text>
      </svg>
      <ArrowDown size={18} strokeWidth={1.4} />
    </a>
  );
}

function Hero() {
  const sectionRef = useRef<HTMLElement>(null);
  const reduceMotion = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: sectionRef, offset: ["start start", "end start"] });
  const imageY = useTransform(scrollYProgress, [0, 1], ["0%", reduceMotion ? "0%" : "12%"]);
  const title = ["Designing spaces", "of silence &", "proportion."];

  return (
    <section className="hero" id="top" ref={sectionRef}>
      <div className="hero-topline">
        <span>[ EST. 2018 — SCANDINAVIA / KYOTO ]</span>
        <span>ARCHITECTURE · INTERIORS · OBJECTS</span>
      </div>
      <div className="hero-layout">
        <div className="hero-copy">
          <p className="kicker"><span /> Architecture as restraint</p>
          <h1 aria-label="Designing spaces of silence and proportion">
            {title.map((line, index) => (
              <span className="line-mask" key={line}>
                <motion.span
                  initial={{ y: "110%" }}
                  animate={{ y: 0 }}
                  transition={{ duration: 1.05, delay: 0.16 + index * 0.12, ease: [0.16, 1, 0.3, 1] }}
                >
                  {index === 1 ? <><em>of silence</em> &amp;</> : line}
                </motion.span>
              </span>
            ))}
          </h1>
          <div className="hero-intro">
            <span className="project-count">01—24</span>
            <p>We shape quiet homes through measured light, honest materials and the space between essential things.</p>
          </div>
        </div>
        <motion.figure className="hero-visual" style={{ y: imageY }}>
          <img src={images.hero} alt="Sunlit minimal concrete residence framed by trees" />
          <figcaption>
            <span>Villa Sør / 2025</span>
            <span>59.9139° N, 10.7522° E</span>
          </figcaption>
        </motion.figure>
      </div>
      <ScrollSeal />
    </section>
  );
}

function SelectedWorks() {
  const sectionRef = useRef<HTMLElement>(null);
  const reduceMotion = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: sectionRef, offset: ["start start", "end end"] });
  const rawX = useTransform(scrollYProgress, [0, 1], ["0%", reduceMotion ? "0%" : "-67.5%"]);
  const x = useSpring(rawX, { stiffness: 90, damping: 24, mass: 0.55 });

  return (
    <section className="works-shell" id="works" ref={sectionRef}>
      <div className="works-sticky">
        <div className="section-heading works-heading">
          <p>Selected works</p>
          <span>Four studies in light and shelter</span>
          <strong>2022—26</strong>
        </div>
        <motion.div className="works-track" style={{ x }}>
          {projects.map((project) => (
            <article className="project-card" key={project.index}>
              <a href="#inquiry" aria-label={`View ${project.name}`}>
                <div className="project-image">
                  <img src={project.image} alt={`${project.name} architectural project`} loading="lazy" />
                  <span className="view-project"><ArrowUpRight size={19} /> View project</span>
                </div>
                <div className="project-info">
                  <span>{project.index}</span>
                  <h2>{project.name}</h2>
                  <div><span>{project.area}</span><span>{project.place}</span></div>
                </div>
              </a>
            </article>
          ))}
        </motion.div>
        <div className="works-progress" aria-hidden="true"><motion.span style={{ scaleX: scrollYProgress }} /></div>
      </div>
    </section>
  );
}

function BlueprintSlider() {
  const [split, setSplit] = useState(52);

  return (
    <section className="blueprint-section" aria-labelledby="blueprint-title">
      <div className="section-heading blueprint-heading">
        <p>Drawing / Dwelling</p>
        <h2 id="blueprint-title">From measured line<br />to lived atmosphere.</h2>
        <span>Drag to compare</span>
      </div>
      <div className="comparison" style={{ "--split": `${split}%` } as React.CSSProperties}>
        <div className="blueprint-layer" aria-hidden="true">
          <div className="blueprint-grid" />
          <svg viewBox="0 0 1200 720" preserveAspectRatio="none">
            <path d="M90 600V135h930v465H90Zm0-215h260V135m0 250h360V135m0 250h310M350 600V480h360v120M90 290h260M710 270h310" />
            <path className="detail" d="M135 175h170v78H135zm620 20h220v135H755zM420 430h220v120H420zM140 440h155v105H140z" />
            <circle cx="530" cy="275" r="62" /><circle cx="530" cy="275" r="8" />
          </svg>
          <div className="blueprint-label label-a">A.03 / ENTRY AXIS</div>
          <div className="blueprint-label label-b">SECTION 1:50</div>
          <div className="blueprint-label label-c">LIGHT WELL +3.20</div>
        </div>
        <div className="reality-layer">
          <img src={images.reality} alt="Completed warm minimalist interior" loading="lazy" />
          <span>BUILT / AUTUMN LIGHT 16:24</span>
        </div>
        <div className="divider" aria-hidden="true"><span><MoveHorizontal size={19} /></span></div>
        <input
          className="comparison-input"
          type="range"
          min="10"
          max="90"
          value={split}
          onChange={(event) => setSplit(Number(event.target.value))}
          aria-label="Compare architectural blueprint and finished interior"
        />
        <span className="comparison-side comparison-side-left">Blueprint</span>
        <span className="comparison-side comparison-side-right">Reality</span>
      </div>
    </section>
  );
}

function Philosophy() {
  const principles = [
    { number: "I", title: "Proportion", body: "Every opening, threshold and volume is tuned to the human body before it becomes a drawing." },
    { number: "II", title: "Light", body: "Daylight is treated as a material: reflected, softened and framed to reveal the rhythm of a room." },
    { number: "III", title: "Materiality", body: "We choose surfaces that age with grace—oak, linen, limewash, stone and quietly expressed structure." },
  ];
  const textures = [
    { name: "Raw linen", detail: "Belgian flax / unbleached", image: images.textureLinen },
    { name: "Fluted oak", detail: "Nordic white oak / soap finish", image: images.textureOak },
    { name: "Bush-hammered limestone", detail: "Gotland stone / honed edge", image: images.textureStone },
  ];

  return (
    <section className="philosophy" id="method">
      <div className="philosophy-copy">
        <p className="section-label">Our method / 03 principles</p>
        <h2>Nothing added<br />without reason.</h2>
        <div className="principle-list">
          {principles.map((principle) => (
            <article key={principle.number}>
              <span>{principle.number}</span>
              <div><h3>{principle.title}</h3><p>{principle.body}</p></div>
            </article>
          ))}
        </div>
      </div>
      <div className="texture-stack">
        {textures.map((texture, index) => (
          <motion.figure
            className={`texture-card texture-${index + 1}`}
            key={texture.name}
            initial={{ opacity: 0, y: 70 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, amount: 0.24 }}
            transition={{ duration: 0.8, delay: index * 0.08, ease: [0.16, 1, 0.3, 1] }}
          >
            <img src={texture.image} alt={`${texture.name} material detail`} loading="lazy" />
            <figcaption><strong>{texture.name}</strong><span>{texture.detail}</span></figcaption>
          </motion.figure>
        ))}
      </div>
    </section>
  );
}

function Marquee() {
  return (
    <div className="marquee" aria-hidden="true">
      <div>
        <span>SPACE / LIGHT / MATTER / SILENCE / </span>
        <span>SPACE / LIGHT / MATTER / SILENCE / </span>
      </div>
    </div>
  );
}

function Awards() {
  const [preview, setPreview] = useState<{ index: number; x: number; y: number } | null>(null);

  return (
    <section className="awards" id="studio" onMouseLeave={() => setPreview(null)}>
      <div className="section-heading awards-heading">
        <p>Studio index</p>
        <h2>Recognition, selected.</h2>
        <span>Oslo / Kyoto</span>
      </div>
      <div className="awards-list">
        {awards.map((award, index) => (
          <a
            href="#inquiry"
            className="award-row"
            key={award.title}
            onMouseEnter={(event) => setPreview({ index, x: event.clientX, y: event.clientY })}
            onMouseMove={(event) => setPreview({ index, x: event.clientX, y: event.clientY })}
            onFocus={() => setPreview(null)}
          >
            <span>{award.year}</span>
            <strong>{award.title}</strong>
            <span>{award.studio}</span>
            <ArrowUpRight size={18} strokeWidth={1.4} />
          </a>
        ))}
      </div>
      <AnimatePresence>
        {preview && (
          <motion.div
            className="award-preview"
            style={{ left: preview.x, top: preview.y }}
            initial={{ opacity: 0, scale: 0.92, rotate: -2 }}
            animate={{ opacity: 1, scale: 1, rotate: 2 }}
            exit={{ opacity: 0, scale: 0.96 }}
            transition={{ duration: 0.18 }}
          >
            <img src={awards[preview.index].image} alt="" />
          </motion.div>
        )}
      </AnimatePresence>
    </section>
  );
}

function Inquiry() {
  const [sent, setSent] = useState(false);
  const year = useMemo(() => new Date().getFullYear(), []);

  return (
    <footer className="inquiry" id="inquiry">
      <div className="inquiry-intro">
        <p className="section-label">Begin a conversation</p>
        <h2>Have a place<br />in mind?</h2>
        <p>Tell us about the site, the light and how you hope to live there. We answer personally within three studio days.</p>
      </div>
      <form
        className="inquiry-form"
        onSubmit={(event) => {
          event.preventDefault();
          setSent(true);
        }}
      >
        <label><span>Your name</span><input required name="name" autoComplete="name" placeholder="Name / Company" /></label>
        <label><span>Email address</span><input required type="email" name="email" autoComplete="email" placeholder="you@studio.com" /></label>
        <label><span>Project location</span><input name="location" placeholder="City / Country" /></label>
        <label><span>A few words</span><textarea required name="message" rows={2} placeholder="Residence, renovation, collaboration…" /></label>
        <button type="submit">
          {sent ? "Inquiry received" : "Send inquiry"}
          {sent ? <span aria-hidden="true">✓</span> : <Send size={17} strokeWidth={1.5} />}
        </button>
      </form>
      <div className="footer-meta">
        <span>© {year} STUDIO NORD / ISLAND</span>
        <a href="mailto:studio@nord-island.example">STUDIO@NORD-ISLAND.COM</a>
        <span>OSLO · KYOTO · WORLDWIDE</span>
      </div>
      <div className="footer-watermark" aria-hidden="true">NORD / ISLAND</div>
    </footer>
  );
}

export default function App() {
  return (
    <>
      <Header />
      <main>
        <Hero />
        <SelectedWorks />
        <BlueprintSlider />
        <Philosophy />
        <Marquee />
        <Awards />
      </main>
      <Inquiry />
    </>
  );
}
