import type { Metadata } from "next";
import { IBM_Plex_Mono, Instrument_Serif, Manrope } from "next/font/google";
import "./globals.css";

const body = Manrope({ subsets: ["latin"], variable: "--font-body", display: "swap" });
const editorial = Instrument_Serif({ subsets: ["latin"], weight: "400", variable: "--font-editorial", display: "swap" });
const utility = IBM_Plex_Mono({ subsets: ["latin"], weight: ["400", "500", "600"], variable: "--font-utility", display: "swap" });

export const metadata: Metadata = {
  title: "Frontend Craft - Design judgment for coding agents",
  description: "Frontend design and rendered QA for coding agents.",
  icons: {
    icon: "/brand/frontend-craft-mark.svg",
  },
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body className={`${body.variable} ${editorial.variable} ${utility.variable}`}>{children}</body></html>;
}
