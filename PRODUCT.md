# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Two audiences, with equal weight (confirmed 02/12/2026):

- **Owners of small markets and atacarejos in the interior of Brazil.** Not very technical. Many come from a legacy system (Gestão Fácil) and a separate spreadsheet-like tool for the money side. They need a register that keeps selling when the internet drops, fiscal notes that just work, and someone close who answers.
- **Partners:** payment companies (Stone first, for the card and Pix integration) and sales representatives who resell and support the products in their region. They need to see a real, serious company with a working product.

## Product Purpose

The site is the public face of **GKS Soluções Digitais Ltda**, a small software company (CNPJ 54.732.472/0001-68, Belo Horizonte, MG, Simples Nacional). It presents the company and its two products and leads the visitor to a WhatsApp conversation, where the demonstration is arranged. Success: a store owner or a partner starts a conversation; the Stone partner form can point to it as the company site.

## Positioning

Software written from scratch for the reality of the interior store: installed inside the store (sells without internet), screens and keys the cashier already knows, NFC-e and NF-e handled, close support. Sold together with a sales mentorship (Mercado Ágil).

## Products

- **Mercado Ágil:** management and point of sale for markets and atacarejos. Register with familiar shortcut keys that sells offline; NFC-e at the registers and NF-e from the quote; stock, XML note entry, labels and scale; crediário, payables and receivables, cash conference and monthly result; promotions, wholesale price and sales reports; daily backup and automatic updates. Status: being implanted at the first client (pilot).
- **ÁgilCast:** indoor media (digital signage). Store TVs showing offers, prices and ads; runs on a Smart TV or a cheap TV stick; keeps playing without internet; one program per sector (butcher, produce, bakery, registers); web panel to change offers from anywhere; partner ads with a report of what played; also for gyms, clinics, pharmacies and franchises. Public app at https://agilcast.vercel.app/.

## Capabilities and Constraints

- Static site on GitHub Pages: plain HTML/CSS, one `index.html`, images in `img/`. No build step, no framework.
- Primary action: WhatsApp (+55 98 98443-7258, link `https://wa.me/5598984437258`). Secondary: e-mail contato@gkssolucoes.com.br.
- Show legal name and CNPJ in the footer and company block; never the full street address (only "Belo Horizonte, MG").
- Prices and plans are undecided: never show prices.
- Product names may change later; the company name is the stable identity.

## Brand Commitments

- Company: GKS Soluções Digitais. Logo "Tela ligada" (02/12/2026): a squared G drawn as a screen, with a green "on" light (#16A34A; #22C55E on dark). Files and rules in `marca/README.md`.
- Mercado Ágil: green, primary #15803D (its system default color).
- ÁgilCast: wordmark "**Ágil**Cast" (Ágil bold #0066FF, Cast light #334155), play symbol with two waves in a #0066FF → #00C2FF gradient, Inter font. Source: `agilcast-saas/docs/specs/05-brand-identity.md`.
- Voice: Brazilian Portuguese, simple and direct, as if talking to a store owner. No tech jargon in headlines.

## Evidence on Hand

- `img/caixa-mercado-agil.jpg`: real screenshot of the Mercado Ágil register with fictitious data ("Mercadinho Exemplo"). More fictitious register screenshots exist in the Mercado Ágil project.
- No customer logos, testimonials, numbers, press or case studies yet. **Do not name the pilot store** (not authorized) and do not invent clients, counts, ratings or quotes.

## Product Principles

1. Truth over polish: only claims the products already deliver.
2. Talk like the store owner talks.
3. One clear next step: start a WhatsApp conversation.
4. The company is the anchor; each product has its own space and colors.
