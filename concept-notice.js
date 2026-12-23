import { basename } from 'path'

// This site is an unofficial redesign of a real company's website, so every page says so.
// Pages that copy the company's contact, ad, jobs, legal or news content stay out of search.
const site = 'https://shubham-sahu.me/M-indicator-2.0/'
const pages = {
    'index.html': {
        title: 'M-Indicator 2.0: an unofficial website concept by Shubham Sahu',
        description: 'An unofficial redesign of the m-Indicator website, made as a design concept. It is not the m-Indicator app and is not affiliated with Mobond. Links to the official app are on the page.',
        path: '',
    },
    'upcoming.html': {
        title: 'M-Indicator 2.0 feature concept: crowd per coach and delay risk (unofficial)',
        description: 'A design concept for crowd levels per coach, delay risk and megablock rerouting on Mumbai locals. Sample data only, not affiliated with Mobond.',
        path: 'upcoming.html',
    },
    'news.html': { title: 'News page mock-up | M-Indicator 2.0 concept (unofficial)', noindex: true },
    'resumedb.html': { title: 'ResumeDB page mock-up | M-Indicator 2.0 concept (unofficial)', noindex: true },
    'ad.html': { title: 'Advertising page mock-up | M-Indicator 2.0 concept (unofficial)', noindex: true },
    'contact.html': { title: 'Contact page mock-up | M-Indicator 2.0 concept (unofficial)', noindex: true },
    'terms.html': { title: 'Terms page mock-up | M-Indicator 2.0 concept (unofficial)', noindex: true },
    '404.html': { title: 'Page not found | M-Indicator 2.0 concept (unofficial)', noindex: true },
}

const style = `<style>
:root{--notice-h:40px}
.concept-notice{position:fixed;top:0;left:0;right:0;height:var(--notice-h);z-index:1001;display:flex;align-items:center;justify-content:center;padding:0 16px;background:#1A1A1A;color:#fff;font:500 14px/1.4 'Inter',system-ui,sans-serif;text-align:center}
.concept-notice p{margin:0;max-width:none;color:inherit;font:inherit}
.concept-notice a{color:#fff;text-decoration:underline;text-underline-offset:3px}
body{padding-top:var(--notice-h)}
.navbar{top:var(--notice-h)!important}
@media(max-width:720px){:root{--notice-h:64px}.concept-notice{font-size:13px}}
</style>`

const notice = `<div class="concept-notice" role="note"><p>Unofficial design concept by <a href="https://shubham-sahu.me/projects/m-indicator/">Shubham Sahu</a>. Not the m-Indicator app or company. <a href="https://play.google.com/store/apps/details?id=com.mobond.mindicator">Get the official app</a></p></div>`

export default function conceptNotice() {
    return {
        name: 'concept-notice',
        transformIndexHtml(html, ctx) {
            const file = basename(ctx.filename)
            const page = pages[file]
            if (!page) throw new Error(`concept-notice: add ${file} to the page table`)
            const meta = page.noindex
                ? '<meta name="robots" content="noindex,follow">'
                : `<meta name="description" content="${page.description}"><link rel="canonical" href="${site}${page.path}">`
            return html
                .replace(/<title>[\s\S]*?<\/title>/, `<title>${page.title}</title>${meta}`)
                .replace('</head>', `${style}</head>`)
                .replace(/<body([^>]*)>/, `<body$1>${notice}`)
        },
    }
}
