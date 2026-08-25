/** @type {import('next').NextConfig} */
const nextConfig = {
  output: "export",
  reactStrictMode: true,
  agentRules: false,
  images: {
    unoptimized: true,
  },
};

export default nextConfig;
