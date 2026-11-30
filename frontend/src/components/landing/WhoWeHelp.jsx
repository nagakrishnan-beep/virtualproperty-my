import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Building, Home, Presentation, Store, Landmark, Wrench } from "lucide-react";
import { Reveal, EASE } from "../../lib/motion";

const SEGMENTS = [
  {
    label: "Property Developers",
    icon: Building,
    value: "Launch developments with immersive experiences that let buyers explore before they visit.",
  },
  {
    label: "Real Estate",
    icon: Home,
    value: "Show properties remotely, qualify interest and create richer buyer experiences.",
  },
  {
    label: "Sales Galleries",
    icon: Presentation,
    value: "Put the show unit in front of buyers who can't visit the gallery, including overseas buyers.",
  },
  {
    label: "Commercial Spaces",
    icon: Store,
    value: "Market offices, retail and industrial space for sale and lease with measurable 3D tours.",
  },
  {
    label: "REITs & Asset Owners",
    icon: Landmark,
    value: "Keep an accurate digital record of every asset for leasing, due diligence and reporting.",
  },
  {
    label: "Facilities & Strata",
    icon: Wrench,
    value: "Give facilities and strata teams a measurable Digital Twin for handover and maintenance.",
  },
];

export default function WhoWeHelp() {
  const [active, setActive] = useState(0);

  return (
    <section
      id="who-we-help"
      data-testid="who-we-help-section"
      className="relative bg-[#08080a] text-white py-24 md:py-36 grain"
    >
      <div className="mx-auto max-w-[1400px] px-5 md:px-10">
        <Reveal>
          <div className="flex items-center gap-3 mb-6">
            <span className="h-px w-10 bg-grad" />
            <span className="eyebrow text-white/50">Who We Help</span>
          </div>
          <h2 className="font-display text-[10vw] md:text-[5rem] leading-[0.92] max-w-[15ch]">
            Built for people who need{" "}
            <span className="text-gradient">space to sell itself.</span>
          </h2>
        </Reveal>

        <div className="mt-16">
          {SEGMENTS.map((s, i) => {
            const isActive = active === i;
            const Icon = s.icon;
            return (
              <div
                key={s.label}
                className="group border-t border-white/10"
                style={{ opacity: isActive ? 1 : 0.4, transition: "opacity 0.4s ease" }}
              >
                <button
                  type="button"
                  data-testid={`segment-${i}`}
                  onMouseEnter={() => setActive(i)}
                  onFocus={() => setActive(i)}
                  onClick={() => setActive(i)}
                  aria-expanded={isActive}
                  aria-controls={`segment-panel-${i}`}
                  className="w-full text-left flex items-center gap-5 md:gap-8 py-6 md:py-8"
                >
                  <span
                    className="font-mono-vp text-xs w-8 shrink-0"
                    style={{ color: isActive ? "#f4b14c" : "rgba(255,255,255,0.4)" }}
                  >
                    {String(i + 1).padStart(2, "0")}
                  </span>
                  <Icon
                    className="w-6 h-6 shrink-0 transition-colors duration-300"
                    style={{ color: isActive ? "#e27b29" : "rgba(255,255,255,0.5)" }}
                    aria-hidden="true"
                  />
                  <span
                    className="font-display text-2xl md:text-4xl lg:text-5xl transition-transform duration-500"
                    style={{ transform: isActive ? "translateX(8px)" : "none" }}
                  >
                    {s.label}
                  </span>
                </button>
                <AnimatePresence>
                  {isActive && (
                    <motion.div
                      id={`segment-panel-${i}`}
                      initial={{ opacity: 0, height: 0 }}
                      animate={{ opacity: 1, height: "auto" }}
                      exit={{ opacity: 0, height: 0 }}
                      transition={{ duration: 0.4, ease: EASE }}
                      className="overflow-hidden"
                    >
                      <p className="pb-7 pl-[52px] md:pl-[76px] max-w-2xl text-base md:text-lg text-white/70 font-sans-vp leading-relaxed">
                        {s.value}
                      </p>
                    </motion.div>
                  )}
                </AnimatePresence>
              </div>
            );
          })}
          <span className="block border-t border-white/10" />
        </div>
      </div>
    </section>
  );
}
