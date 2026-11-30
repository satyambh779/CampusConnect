import os
from PIL import Image, ImageDraw, ImageFont

# Define Color Palette
C_OBSIDIAN = (15, 23, 42)      # #0F172A
C_FOREST = (20, 90, 66)        # #145A42
C_FOREST_HOVER = (14, 61, 45)  # #0E3D2D
C_EMERALD = (5, 150, 105)      # #059669
C_EMERALD_BG = (236, 253, 245) # #ECFDF5
C_EMERALD_TXT = (4, 120, 87)   # #047857
C_BG = (248, 250, 252)         # #F8FAFC
C_WHITE = (255, 255, 255)
C_BORDER = (226, 232, 240)     # #E2E8F0
C_BORDER_DARK = (203, 213, 225)# #CBD5E1
C_MUTED = (100, 116, 139)      # #64748B
C_TEXT = (15, 23, 42)          # #0F172A
C_AMBER_BG = (254, 243, 199)   # #FEF3C7
C_AMBER_TXT = (180, 83, 9)     # #B45309
C_ROSE_BG = (255, 241, 242)    # #FFF1F2
C_ROSE_TXT = (190, 18, 60)     # #BE123C
C_BLUE_BG = (239, 246, 255)    # #EFF6FF
C_BLUE_TXT = (29, 78, 216)     # #1D4ED8

FONT_PATH = "/System/Library/Fonts/Helvetica.ttc"

def get_font(size, bold=False):
    index = 1 if bold else 0
    try:
        return ImageFont.truetype(FONT_PATH, size, index=index)
    except Exception:
        try:
            return ImageFont.truetype("/System/Library/Fonts/Geneva.ttf", size)
        except Exception:
            return ImageFont.load_default()

def draw_browser_frame(draw, w, h, url_text):
    # Top bar
    draw.rectangle([0, 0, w, 44], fill=(241, 245, 249))
    draw.line([0, 44, w, 44], fill=C_BORDER, width=1)
    # Traffic dots
    draw.ellipse([16, 15, 28, 27], fill=(239, 68, 68))
    draw.ellipse([36, 15, 48, 27], fill=(245, 158, 11))
    draw.ellipse([56, 15, 68, 27], fill=(16, 185, 129))
    # URL pill
    url_w = 480
    url_x = (w - url_w) // 2
    draw.rounded_rectangle([url_x, 9, url_x + url_w, 35], radius=6, fill=C_WHITE, outline=C_BORDER)
    f_url = get_font(12)
    draw.text((url_x + 16, 15), url_text, fill=C_MUTED, font=f_url)

def draw_badge(draw, x, y, text, font, bg_color, text_color, radius=5):
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    px, py = 8, 4
    draw.rounded_rectangle([x, y, x + tw + px*2, y + th + py*2], radius=radius, fill=bg_color)
    draw.text((x + px, y + py - bbox[1]), text, fill=text_color, font=font)
    return tw + px*2

def draw_button(draw, x, y, text, font, bg_color, text_color, px=14, py=8, radius=6, outline=None):
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    bw = tw + px*2
    bh = th + py*2
    draw.rounded_rectangle([x, y, x + bw, y + bh], radius=radius, fill=bg_color, outline=outline)
    draw.text((x + px, y + py - bbox[1]), text, fill=text_color, font=font)
    return bw, bh

# =========================================================================
# 1. SCREENSHOT: LANDING PAGE & HERO
# =========================================================================
def render_landing_page():
    w, h = 1400, 850
    img = Image.new("RGB", (w, h), C_BG)
    draw = ImageDraw.Draw(img)
    draw_browser_frame(draw, w, h, "https://campusconnect.edu/")

    # Navbar
    nav_y = 45
    draw.rectangle([0, nav_y, w, nav_y + 60], fill=C_WHITE)
    draw.line([0, nav_y + 60, w, nav_y + 60], fill=C_BORDER, width=1)
    # Logo
    f_logo = get_font(18, bold=True)
    draw.text((80, nav_y + 18), "CampusConnect", fill=C_FOREST, font=f_logo)
    # Nav links
    f_nav = get_font(13)
    draw.text((280, nav_y + 22), "Discover Jobs", fill=C_TEXT, font=f_nav)
    draw.text((400, nav_y + 22), "Companies", fill=C_MUTED, font=f_nav)
    draw.text((500, nav_y + 22), "For Recruiters", fill=C_MUTED, font=f_nav)
    # Nav Right Actions
    draw_button(draw, w - 270, nav_y + 12, "Sign In", get_font(12, bold=True), C_WHITE, C_TEXT, px=14, py=7, outline=C_BORDER)
    draw_button(draw, w - 180, nav_y + 12, "Create Profile", get_font(12, bold=True), C_FOREST, C_WHITE, px=16, py=7)

    # Hero Content Section
    hero_top = 150
    draw_badge(draw, 80, hero_top, "Campus Recruitment Platform", get_font(11, bold=True), C_WHITE, C_MUTED, radius=12)
    draw.rounded_rectangle([80, hero_top, 80 + 195, hero_top + 22], radius=12, outline=C_BORDER)

    f_hero_h1 = get_font(38, bold=True)
    draw.text((80, hero_top + 36), "Find opportunities that", fill=C_TEXT, font=f_hero_h1)
    draw.text((80, hero_top + 84), "move your career forward.", fill=C_FOREST, font=f_hero_h1)

    f_sub = get_font(15)
    draw.text((80, hero_top + 148), "From early internships to high-growth roles, CampusConnect connects ambitious", fill=C_MUTED, font=f_sub)
    draw.text((80, hero_top + 172), "university students with verified corporate partners using AI compatibility matching.", fill=C_MUTED, font=f_sub)

    # Action Buttons
    draw_button(draw, 80, hero_top + 220, "+ Create Profile", get_font(14, bold=True), C_FOREST, C_WHITE, px=22, py=12, radius=8)
    draw_button(draw, 240, hero_top + 220, "Explore Opportunities ->", get_font(14, bold=True), C_OBSIDIAN, C_WHITE, px=22, py=12, radius=8)
    draw_button(draw, 455, hero_top + 220, "Post a Role", get_font(14, bold=True), C_WHITE, C_TEXT, px=20, py=12, radius=8, outline=C_BORDER)

    # Trust stats under CTA
    f_stat_lbl = get_font(12, bold=True)
    draw.text((80, hero_top + 288), "✓  Vetted Corporate Partners", fill=C_EMERALD, font=f_stat_lbl)
    draw.text((275, hero_top + 288), "✓  Transparent Pipeline Tracking", fill=C_EMERALD, font=f_stat_lbl)
    draw.text((495, hero_top + 288), "✓  Automated Job Match & Apply", fill=C_EMERALD, font=f_stat_lbl)

    # Right Hero Card: Opportunity Showcase
    rc_x, rc_y = 800, hero_top + 20
    draw.rounded_rectangle([rc_x, rc_y, rc_x + 520, rc_y + 440], radius=16, fill=C_WHITE, outline=C_BORDER)
    # Header inside card
    draw.rectangle([rc_x, rc_y, rc_x + 520, rc_y + 45], fill=C_BG)
    draw.text((rc_x + 20, rc_y + 14), "Opportunity Board Preview", fill=C_MUTED, font=get_font(12, bold=True))
    draw_badge(draw, rc_x + 410, rc_y + 11, "Live Hiring", get_font(11, bold=True), C_EMERALD_BG, C_EMERALD_TXT)

    # Featured Job Item 1
    job1_y = rc_y + 65
    draw.rounded_rectangle([rc_x + 20, job1_y, rc_x + 500, job1_y + 105], radius=10, fill=C_WHITE, outline=C_BORDER)
    draw.text((rc_x + 36, job1_y + 14), "Product Engineer Intern", fill=C_TEXT, font=get_font(16, bold=True))
    draw.text((rc_x + 36, job1_y + 38), "Linear Systems • Bangalore / Remote", fill=C_MUTED, font=get_font(12))
    draw_badge(draw, rc_x + 36, job1_y + 68, "React", get_font(11), C_BG, C_MUTED)
    draw_badge(draw, rc_x + 92, job1_y + 68, "TypeScript", get_font(11), C_BG, C_MUTED)
    draw_badge(draw, rc_x + 172, job1_y + 68, "Node.js", get_font(11), C_BG, C_MUTED)
    draw_badge(draw, rc_x + 380, job1_y + 18, "95% Match", get_font(12, bold=True), C_EMERALD_BG, C_EMERALD_TXT, radius=6)

    # Featured Job Item 2
    job2_y = job1_y + 120
    draw.rounded_rectangle([rc_x + 20, job2_y, rc_x + 500, job2_y + 105], radius=10, fill=C_WHITE, outline=C_BORDER)
    draw.text((rc_x + 36, job2_y + 14), "Full Stack Developer", fill=C_TEXT, font=get_font(16, bold=True))
    draw.text((rc_x + 36, job2_y + 38), "Satyam Firm • Delhi / Hybrid", fill=C_MUTED, font=get_font(12))
    draw_badge(draw, rc_x + 36, job2_y + 68, "MongoDB", get_font(11), C_BG, C_MUTED)
    draw_badge(draw, rc_x + 115, job2_y + 68, "Express", get_font(11), C_BG, C_MUTED)
    draw_badge(draw, rc_x + 182, job2_y + 68, "React", get_font(11), C_BG, C_MUTED)
    draw_badge(draw, rc_x + 380, job2_y + 18, "92% Match", get_font(12, bold=True), C_EMERALD_BG, C_EMERALD_TXT, radius=6)

    # Stats bottom mini row inside right card
    draw.rounded_rectangle([rc_x + 20, job2_y + 120, rc_x + 250, job2_y + 180], radius=8, fill=C_BG, outline=C_BORDER)
    draw.text((rc_x + 32, job2_y + 128), "Active Positions", fill=C_MUTED, font=get_font(11))
    draw.text((rc_x + 32, job2_y + 146), "2,400+ Roles", fill=C_TEXT, font=get_font(15, bold=True))

    draw.rounded_rectangle([rc_x + 270, job2_y + 120, rc_x + 500, job2_y + 180], radius=8, fill=C_BG, outline=C_BORDER)
    draw.text((rc_x + 282, job2_y + 128), "Avg Response Time", fill=C_MUTED, font=get_font(11))
    draw.text((rc_x + 282, job2_y + 146), "4.8 Days Turnaround", fill=C_FOREST, font=get_font(15, bold=True))

    # Bottom strip feature highlights
    bot_y = 660
    draw.line([80, bot_y, w - 80, bot_y], fill=C_BORDER, width=1)
    step_w = (w - 160) // 3
    steps = [
        ("01", "AI Compatibility Engine", "Automated skill overlap and CGPA cutoff scoring (0-100%)."),
        ("02", "Autonomous Auto Apply", "Set preferences once; system applies automatically within daily limits."),
        ("03", "Smart Interview Hub", "Dispatch rounds, accept invites, and join online video meetings directly."),
    ]
    for i, (num, title, desc) in enumerate(steps):
        sx = 80 + i * step_w
        draw.text((sx, bot_y + 24), num, fill=C_FOREST, font=get_font(18, bold=True))
        draw.text((sx + 36, bot_y + 24), title, fill=C_TEXT, font=get_font(14, bold=True))
        draw.text((sx + 36, bot_y + 48), desc, fill=C_MUTED, font=get_font(12))

    return img

# =========================================================================
# 2. SCREENSHOT: STUDENT DASHBOARD & AUTO APPLY
# =========================================================================
def render_student_dashboard():
    w, h = 1400, 850
    img = Image.new("RGB", (w, h), C_BG)
    draw = ImageDraw.Draw(img)
    draw_browser_frame(draw, w, h, "https://campusconnect.edu/student-dashboard")

    # Left Sidebar
    side_w = 230
    draw.rectangle([0, 45, side_w, h], fill=C_WHITE)
    draw.line([side_w, 45, side_w, h], fill=C_BORDER, width=1)

    draw.text((24, 65), "CampusConnect", fill=C_FOREST, font=get_font(16, bold=True))
    draw.line([16, 95, side_w - 16, 95], fill=C_BORDER, width=1)

    nav_items = [
        ("Dashboard Overview", True),
        ("Discover Jobs", False),
        ("My Applications", False),
        ("Interviews Hub", False),
        ("Auto Apply Rules", False),
        ("My Profile", False),
        ("Settings", False),
    ]
    cur_ny = 110
    for name, active in nav_items:
        if active:
            draw.rounded_rectangle([16, cur_ny, side_w - 16, cur_ny + 34], radius=6, fill=C_FOREST)
            draw.text((32, cur_ny + 8), name, fill=C_WHITE, font=get_font(12, bold=True))
        else:
            draw.text((32, cur_ny + 8), name, fill=C_MUTED, font=get_font(12))
        cur_ny += 40

    # Sidebar Bottom Profile Badge
    draw.rounded_rectangle([16, h - 90, side_w - 16, h - 20], radius=8, fill=C_BG, outline=C_BORDER)
    draw.text((28, h - 80), "Rajesh Kumar", fill=C_TEXT, font=get_font(12, bold=True))
    draw.text((28, h - 62), "B.Tech CSE '26", fill=C_MUTED, font=get_font(11))
    draw_badge(draw, 28, h - 44, "Placement Verified", get_font(10, bold=True), C_EMERALD_BG, C_EMERALD_TXT)

    # Top Header inside Main Content Area
    main_x = side_w + 24
    top_y = 60
    draw.text((main_x, top_y), "Dashboard Overview", fill=C_TEXT, font=get_font(20, bold=True))
    draw.text((main_x, top_y + 26), "Track your career progress, live match scores, and autonomous applications.", fill=C_MUTED, font=get_font(12))

    # Search bar & Notifs
    draw.rounded_rectangle([w - 420, top_y, w - 160, top_y + 36], radius=6, fill=C_WHITE, outline=C_BORDER)
    draw.text((w - 405, top_y + 10), "🔍 Search jobs, skills, companies...", fill=C_MUTED, font=get_font(12))
    draw_badge(draw, w - 145, top_y + 4, "🔔 3 Alerts", get_font(11, bold=True), C_ROSE_BG, C_ROSE_TXT)
    draw_button(draw, w - 70, top_y, "RK", get_font(12, bold=True), C_OBSIDIAN, C_WHITE, px=10, py=8)

    # AI Auto Apply Engine Control Card
    card_y = top_y + 60
    cw = w - main_x - 30
    draw.rounded_rectangle([main_x, card_y, main_x + cw, card_y + 100], radius=12, fill=C_WHITE, outline=C_BORDER)
    # Accent top border
    draw.rounded_rectangle([main_x, card_y, main_x + cw, card_y + 6], radius=4, fill=C_FOREST)
    draw.text((main_x + 24, card_y + 20), "AI Auto Apply Engine", fill=C_TEXT, font=get_font(17, bold=True))
    draw_badge(draw, main_x + 205, card_y + 20, "● ACTIVE & SCANNING", get_font(11, bold=True), C_EMERALD_BG, C_EMERALD_TXT)

    f_sub2 = get_font(12)
    draw.text((main_x + 24, card_y + 48), "Active Criteria: Min Match 75%  •  Min CGPA 7.0  •  Roles: Full Stack, Frontend  •  Locations: Remote, Delhi", fill=C_MUTED, font=f_sub2)
    draw.text((main_x + 24, card_y + 68), "Daily Quota Remaining: 3 of 5 submissions today  •  Strict duplicate protection active", fill=C_FOREST, font=get_font(12, bold=True))

    draw_button(draw, main_x + cw - 280, card_y + 30, "Configure Rules", get_font(12, bold=True), C_WHITE, C_TEXT, px=14, py=9, outline=C_BORDER)
    draw_button(draw, main_x + cw - 150, card_y + 30, "⚡ Scan & Apply Now", get_font(12, bold=True), C_FOREST, C_WHITE, px=16, py=9)

    # 4 KPI Cards
    kpi_y = card_y + 115
    kpi_w = (cw - 36) // 4
    kpis = [
        ("Total Applications", "24", "+12% vs last mo", C_TEXT, C_EMERALD),
        ("Pending Review", "08", "Avg 4.8d turnaround", C_TEXT, C_MUTED),
        ("Shortlisted Roles", "10", "42% conversion", C_FOREST, C_EMERALD),
        ("Upcoming Interviews", "06", "Next: Tomorrow 2 PM", C_EMERALD, C_FOREST),
    ]
    for i, (k_title, k_val, k_delta, k_col, d_col) in enumerate(kpis):
        kx = main_x + i * (kpi_w + 12)
        draw.rounded_rectangle([kx, kpi_y, kx + kpi_w, kpi_y + 90], radius=10, fill=C_WHITE, outline=C_BORDER)
        draw.text((kx + 16, kpi_y + 12), k_title, fill=C_MUTED, font=get_font(11, bold=True))
        draw.text((kx + 16, kpi_y + 34), k_val, fill=k_col, font=get_font(26, bold=True))
        draw.text((kx + 16, kpi_y + 68), k_delta, fill=d_col, font=get_font(11))

    # Bottom Grid: Recent Applications Table
    tbl_y = kpi_y + 105
    tbl_h = h - tbl_y - 20
    draw.rounded_rectangle([main_x, tbl_y, main_x + cw, tbl_y + tbl_h], radius=12, fill=C_WHITE, outline=C_BORDER)
    draw.text((main_x + 20, tbl_y + 14), "Recent Applications & AI Compatibility Breakdown", fill=C_TEXT, font=get_font(14, bold=True))

    # Table Header Row
    th_y = tbl_y + 44
    draw.rectangle([main_x + 12, th_y, main_x + cw - 12, th_y + 28], fill=C_BG)
    f_th = get_font(11, bold=True)
    draw.text((main_x + 24, th_y + 7), "COMPANY & POSITION", fill=C_MUTED, font=f_th)
    draw.text((main_x + 360, th_y + 7), "METHOD", fill=C_MUTED, font=f_th)
    draw.text((main_x + 520, th_y + 7), "MATCH %", fill=C_MUTED, font=f_th)
    draw.text((main_x + 670, th_y + 7), "STATUS", fill=C_MUTED, font=f_th)
    draw.text((main_x + 850, th_y + 7), "ACTION / NEXT STEP", fill=C_MUTED, font=f_th)

    app_rows = [
        ("Satyam Firm", "Associate - Full Stack", "⚡ Auto Applied", C_BLUE_BG, C_BLUE_TXT, "94%", "Interview Scheduled", C_EMERALD_BG, C_EMERALD_TXT, "Join Meet Room"),
        ("Linear Systems", "Frontend Engineer", "Manual", C_BG, C_MUTED, "88%", "Shortlisted", C_EMERALD_BG, C_EMERALD_TXT, "View Invitation"),
        ("Notion Labs", "UI/UX Platform Intern", "⚡ Auto Applied", C_BLUE_BG, C_BLUE_TXT, "91%", "Under Review", C_AMBER_BG, C_AMBER_TXT, "Track Status"),
        ("Stripe Cloud", "Backend Node Developer", "⚡ Auto Applied", C_BLUE_BG, C_BLUE_TXT, "85%", "Interview Requested", C_AMBER_BG, C_AMBER_TXT, "Confirm Slot"),
        ("Vercel Ecosystem", "Developer Advocate", "Manual", C_BG, C_MUTED, "78%", "Selected / Offer", C_EMERALD_BG, C_EMERALD_TXT, "Review Offer"),
    ]
    cur_ry = th_y + 32
    for comp, pos, method, m_bg, m_txt, score, stat, s_bg, s_txt, act in app_rows:
        draw.line([main_x + 12, cur_ry - 2, main_x + cw - 12, cur_ry - 2], fill=C_BORDER, width=1)
        draw.text((main_x + 24, cur_ry + 6), comp, fill=C_TEXT, font=get_font(12, bold=True))
        draw.text((main_x + 130, cur_ry + 6), f"—  {pos}", fill=C_MUTED, font=get_font(12))

        draw_badge(draw, main_x + 360, cur_ry + 4, method, get_font(10, bold=True), m_bg, m_txt)
        draw_badge(draw, main_x + 520, cur_ry + 4, score, get_font(11, bold=True), C_EMERALD_BG, C_EMERALD_TXT)
        draw_badge(draw, main_x + 670, cur_ry + 4, stat, get_font(11, bold=True), s_bg, s_txt)
        draw.text((main_x + 850, cur_ry + 6), act, fill=C_FOREST, font=get_font(12, bold=True))
        cur_ry += 38

    return img

# =========================================================================
# 3. SCREENSHOT: RECRUITER CANDIDATE PIPELINE & SHORTLISTING
# =========================================================================
def render_recruiter_dashboard():
    w, h = 1400, 850
    img = Image.new("RGB", (w, h), C_BG)
    draw = ImageDraw.Draw(img)
    draw_browser_frame(draw, w, h, "https://campusconnect.edu/recruiter-dashboard")

    # Header
    head_y = 55
    draw.text((60, head_y), "Recruiter Workspace: Candidate Pipeline", fill=C_TEXT, font=get_font(20, bold=True))
    draw.text((60, head_y + 26), "Satyam Firm  •  Position: Associate Full Stack Developer (Req #CC-842)", fill=C_MUTED, font=get_font(12))

    draw_button(draw, w - 240, head_y + 5, "+ Publish New Opportunity", get_font(12, bold=True), C_FOREST, C_WHITE, px=16, py=9)

    # Filter Strip Card
    flt_y = head_y + 60
    draw.rounded_rectangle([60, flt_y, w - 60, flt_y + 65], radius=10, fill=C_WHITE, outline=C_BORDER)

    draw.text((80, flt_y + 14), "Role Filter:", fill=C_MUTED, font=get_font(11))
    draw_badge(draw, 80, flt_y + 32, "Associate Full Stack ▼", get_font(11, bold=True), C_BG, C_TEXT)

    draw.text((280, flt_y + 14), "Min CGPA Cutoff:", fill=C_MUTED, font=get_font(11))
    draw_badge(draw, 280, flt_y + 32, "≥ 7.5 CGPA (Filtered)", get_font(11, bold=True), C_EMERALD_BG, C_EMERALD_TXT)

    draw.text((470, flt_y + 14), "Min AI Compatibility Score:", fill=C_MUTED, font=get_font(11))
    draw_badge(draw, 470, flt_y + 32, "≥ 80% Match Score", get_font(11, bold=True), C_EMERALD_BG, C_EMERALD_TXT)

    draw.text((680, flt_y + 14), "Candidate Status:", fill=C_MUTED, font=get_font(11))
    draw_badge(draw, 680, flt_y + 32, "All Applicants (48) ▼", get_font(11, bold=True), C_BG, C_TEXT)

    draw_button(draw, w - 210, flt_y + 18, "Apply Smart Filters", get_font(11, bold=True), C_OBSIDIAN, C_WHITE, px=14, py=7)

    # Candidate Pipeline Table
    tbl_y = flt_y + 80
    draw.rounded_rectangle([60, tbl_y, w - 60, tbl_y + 320], radius=12, fill=C_WHITE, outline=C_BORDER)

    th_y = tbl_y + 12
    draw.rectangle([72, th_y, w - 72, th_y + 26], fill=C_BG)
    f_th = get_font(11, bold=True)
    draw.text((86, th_y + 6), "STUDENT APPLICANT", fill=C_MUTED, font=f_th)
    draw.text((320, th_y + 6), "EDUCATION & CGPA", fill=C_MUTED, font=f_th)
    draw.text((500, th_y + 6), "VERIFIED SKILLS", fill=C_MUTED, font=f_th)
    draw.text((710, th_y + 6), "AI MATCH SCORE", fill=C_MUTED, font=f_th)
    draw.text((860, th_y + 6), "CURRENT STATUS", fill=C_MUTED, font=f_th)
    draw.text((1060, th_y + 6), "RECRUITER ACTIONS", fill=C_MUTED, font=f_th)

    candidates = [
        ("Rajesh Kumar", "rajesh.k@campus.edu", "B.Tech CSE '26 • 8.4 CGPA", "React, Node.js, Mongo, Express", "94% Match", C_EMERALD_BG, C_EMERALD_TXT, "Shortlisted", C_EMERALD_BG, C_EMERALD_TXT, "Send Interview Invite"),
        ("Priya Sharma", "priya.s@campus.edu", "B.Tech IT '26 • 8.1 CGPA", "React, TypeScript, Redux", "88% Match", C_EMERALD_BG, C_EMERALD_TXT, "Under Review", C_AMBER_BG, C_AMBER_TXT, "Shortlist / Reject"),
        ("Amit Verma", "amit.v@campus.edu", "B.Tech ECE '25 • 7.9 CGPA", "Node.js, Express, SQL, C++", "82% Match", C_EMERALD_BG, C_EMERALD_TXT, "Under Review", C_AMBER_BG, C_AMBER_TXT, "Shortlist / Reject"),
        ("Sneha Patel", "sneha.p@campus.edu", "B.Tech CSE '26 • 8.8 CGPA", "Python, React, AWS, Docker", "90% Match", C_EMERALD_BG, C_EMERALD_TXT, "Interview Scheduled", C_BLUE_BG, C_BLUE_TXT, "View Meeting Link"),
    ]
    cur_cy = th_y + 30
    for name, email, edu, skills, match_s, m_bg, m_txt, st_label, s_bg, s_txt, act_label in candidates:
        draw.line([72, cur_cy - 2, w - 72, cur_cy - 2], fill=C_BORDER, width=1)
        draw.text((86, cur_cy + 8), name, fill=C_TEXT, font=get_font(13, bold=True))
        draw.text((86, cur_cy + 26), email, fill=C_MUTED, font=get_font(10))

        draw.text((320, cur_cy + 14), edu, fill=C_TEXT, font=get_font(11, bold=True))
        draw.text((500, cur_cy + 14), skills, fill=C_MUTED, font=get_font(11))

        draw_badge(draw, 710, cur_cy + 12, match_s, get_font(11, bold=True), m_bg, m_txt)
        draw_badge(draw, 860, cur_cy + 12, st_label, get_font(11, bold=True), s_bg, s_txt)

        if "Invite" in act_label:
            draw_button(draw, 1060, cur_cy + 8, act_label, get_font(11, bold=True), C_FOREST, C_WHITE, px=12, py=6)
        else:
            draw_button(draw, 1060, cur_cy + 8, act_label, get_font(11, bold=True), C_WHITE, C_TEXT, px=10, py=6, outline=C_BORDER)
        cur_cy += 50

    # Match Score Breakdown Modal Preview Card (Bottom Center)
    modal_y = tbl_y + 240
    mw, mh = 680, 220
    mx = (w - mw) // 2
    # Dim overlay
    overlay = Image.new("RGBA", (w, h), (15, 23, 42, 100))
    img.paste(overlay, (0, 0), overlay)
    draw = ImageDraw.Draw(img)

    # Modal Window
    draw.rounded_rectangle([mx, modal_y - 80, mx + mw, modal_y + mh - 80], radius=14, fill=C_WHITE, outline=C_BORDER)
    # Header
    draw.rectangle([mx, modal_y - 80, mx + mw, modal_y - 40], fill=C_BG)
    draw.text((mx + 20, modal_y - 68), "AI Match Breakdown — Rajesh Kumar (94% Compatibility)", fill=C_TEXT, font=get_font(14, bold=True))

    f_m_body = get_font(12)
    draw.text((mx + 24, modal_y - 20), "Position: Full Stack Developer   |   Candidate CGPA: 8.4 (Cutoff: 7.5 ✓)", fill=C_FOREST, font=get_font(12, bold=True))

    draw.text((mx + 24, modal_y + 10), "Matched Technical Skills (45% weight):", fill=C_TEXT, font=get_font(11, bold=True))
    draw_badge(draw, mx + 24, modal_y + 30, "React.js ✓", get_font(10, bold=True), C_EMERALD_BG, C_EMERALD_TXT)
    draw_badge(draw, mx + 110, modal_y + 30, "Node.js ✓", get_font(10, bold=True), C_EMERALD_BG, C_EMERALD_TXT)
    draw_badge(draw, mx + 195, modal_y + 30, "MongoDB ✓", get_font(10, bold=True), C_EMERALD_BG, C_EMERALD_TXT)
    draw_badge(draw, mx + 285, modal_y + 30, "Express.js ✓", get_font(10, bold=True), C_EMERALD_BG, C_EMERALD_TXT)

    draw.text((mx + 24, modal_y + 65), "Missing Skills:", fill=C_MUTED, font=get_font(11, bold=True))
    draw_badge(draw, mx + 120, modal_y + 62, "GraphQL (Nice-to-have)", get_font(10), C_BG, C_MUTED)

    draw.text((mx + 24, modal_y + 95), "Reason: Full criteria satisfied with high academic standing and direct stack alignment.", fill=C_MUTED, font=get_font(11))

    draw_button(draw, mx + mw - 260, modal_y + mh - 130, "Close", get_font(11), C_WHITE, C_TEXT, px=14, py=6, outline=C_BORDER)
    draw_button(draw, mx + mw - 180, modal_y + mh - 130, "Dispatch Interview Invite", get_font(11, bold=True), C_FOREST, C_WHITE, px=16, py=6)

    return img

# =========================================================================
# 4. SCREENSHOT: SMART INTERVIEW MANAGEMENT & SCHEDULING
# =========================================================================
def render_interview_management():
    w, h = 1400, 850
    img = Image.new("RGB", (w, h), C_BG)
    draw = ImageDraw.Draw(img)
    draw_browser_frame(draw, w, h, "https://campusconnect.edu/interviews")

    # Header
    draw.text((80, 65), "Smart Interview Management Hub", fill=C_TEXT, font=get_font(20, bold=True))
    draw.text((80, 92), "Review invitations, join online rooms, or request date/time rescheduling with verified reasons.", fill=C_MUTED, font=get_font(12))

    # Two column layout: Left (Active Interviews), Right (Dispatch / Reschedule details)
    col_w = 580
    left_x = 80
    right_x = w - 80 - col_w
    top_y = 130

    # Left Column: Active Scheduled Interviews
    draw.rounded_rectangle([left_x, top_y, left_x + col_w, top_y + 640], radius=12, fill=C_WHITE, outline=C_BORDER)
    draw.rectangle([left_x, top_y, left_x + col_w, top_y + 44], fill=C_BG)
    draw.text((left_x + 20, top_y + 14), "Upcoming & Confirmed Interviews", fill=C_TEXT, font=get_font(14, bold=True))

    # Interview 1 Card
    i1_y = top_y + 60
    draw.rounded_rectangle([left_x + 20, i1_y, left_x + col_w - 20, i1_y + 160], radius=10, fill=C_WHITE, outline=C_BORDER)
    draw.text((left_x + 36, i1_y + 16), "Satyam Firm — Technical Round 1", fill=C_TEXT, font=get_font(15, bold=True))
    draw.text((left_x + 36, i1_y + 38), "Role: Full Stack Associate Developer", fill=C_MUTED, font=get_font(12))
    draw_badge(draw, left_x + col_w - 180, i1_y + 14, "Interview Scheduled", get_font(11, bold=True), C_EMERALD_BG, C_EMERALD_TXT)

    draw.text((left_x + 36, i1_y + 68), "📅 Tomorrow, Dec 1, 2026   ⏰ 2:00 PM - 3:00 PM IST", fill=C_TEXT, font=get_font(12, bold=True))
    draw.text((left_x + 36, i1_y + 90), "📹 Mode: Online Video Meeting (Google Meet)", fill=C_FOREST, font=get_font(12))

    draw_button(draw, left_x + 36, i1_y + 115, "▶ Join Google Meet Video Room", get_font(12, bold=True), C_FOREST, C_WHITE, px=14, py=7)
    draw_button(draw, left_x + 290, i1_y + 115, "Request Reschedule", get_font(11), C_WHITE, C_TEXT, px=12, py=7, outline=C_BORDER)

    # Interview 2 Card
    i2_y = i1_y + 180
    draw.rounded_rectangle([left_x + 20, i2_y, left_x + col_w - 20, i2_y + 160], radius=10, fill=C_WHITE, outline=C_BORDER)
    draw.text((left_x + 36, i2_y + 16), "Linear Systems — Coding Assessment", fill=C_TEXT, font=get_font(15, bold=True))
    draw.text((left_x + 36, i2_y + 38), "Role: Product Engineer Intern", fill=C_MUTED, font=get_font(12))
    draw_badge(draw, left_x + col_w - 185, i2_y + 14, "Reschedule Requested", get_font(11, bold=True), C_AMBER_BG, C_AMBER_TXT)

    draw.text((left_x + 36, i2_y + 68), "📅 Proposed Slot: Dec 3, 2026   ⏰ 11:00 AM IST", fill=C_TEXT, font=get_font(12, bold=True))
    draw.text((left_x + 36, i2_y + 90), "Reason: University End-Semester Examination conflict", fill=C_AMBER_TXT, font=get_font(11))

    draw_badge(draw, left_x + 36, i2_y + 120, "Awaiting Recruiter Approval", get_font(11, bold=True), C_BG, C_MUTED)

    # Right Column: Recruiter Interview Dispatch Form
    draw.rounded_rectangle([right_x, top_y, right_x + col_w, top_y + 640], radius=12, fill=C_WHITE, outline=C_BORDER)
    draw.rectangle([right_x, top_y, right_x + col_w, top_y + 44], fill=C_BG)
    draw.text((right_x + 20, top_y + 14), "Recruiter Dispatch Modal — Send Formal Invitation", fill=C_TEXT, font=get_font(14, bold=True))

    form_y = top_y + 60
    fields = [
        ("Candidate Name", "Rajesh Kumar (B.Tech CSE '26 — 94% Match)"),
        ("Interview Round", "Technical Round 1 (System Design & Live Coding)"),
        ("Interview Mode", "Online Video (Google Meet / Zoom)"),
        ("Video Meeting Link", "https://meet.google.com/cc-tech-842"),
        ("Scheduled Date & Time", "December 1, 2026 at 14:00 IST (60 mins)"),
        ("Preparation Instructions", "Focus on React state optimization, REST APIs, and MongoDB indexing."),
    ]
    for lbl, val in fields:
        draw.text((right_x + 24, form_y), lbl, fill=C_MUTED, font=get_font(11, bold=True))
        draw.rounded_rectangle([right_x + 24, form_y + 18, right_x + col_w - 24, form_y + 48], radius=6, fill=C_BG, outline=C_BORDER)
        draw.text((right_x + 36, form_y + 26), val, fill=C_TEXT, font=get_font(12))
        form_y += 64

    draw_button(draw, right_x + col_w - 240, form_y + 16, "Cancel", get_font(12), C_WHITE, C_TEXT, px=16, py=9, outline=C_BORDER)
    draw_button(draw, right_x + col_w - 160, form_y + 16, "Dispatch Invitation", get_font(12, bold=True), C_FOREST, C_WHITE, px=18, py=9)

    return img

def main():
    root_dir = "/Users/satyam/Documents/campusconnect"
    out_dir = os.path.join(root_dir, "docs/images")
    sub_dir = os.path.join(root_dir, "campusconnect/docs/images")

    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(sub_dir, exist_ok=True)

    print("Generating website mockups and screenshots...")

    img1 = render_landing_page()
    img1.save(os.path.join(out_dir, "screenshot_landing_page.png"), "PNG")
    img1.save(os.path.join(sub_dir, "screenshot_landing_page.png"), "PNG")
    print("  -> Saved screenshot_landing_page.png")

    img2 = render_student_dashboard()
    img2.save(os.path.join(out_dir, "screenshot_student_dashboard.png"), "PNG")
    img2.save(os.path.join(sub_dir, "screenshot_student_dashboard.png"), "PNG")
    print("  -> Saved screenshot_student_dashboard.png")

    img3 = render_recruiter_dashboard()
    img3.save(os.path.join(out_dir, "screenshot_recruiter_dashboard.png"), "PNG")
    img3.save(os.path.join(sub_dir, "screenshot_recruiter_dashboard.png"), "PNG")
    print("  -> Saved screenshot_recruiter_dashboard.png")

    img4 = render_interview_management()
    img4.save(os.path.join(out_dir, "screenshot_interview_scheduling.png"), "PNG")
    img4.save(os.path.join(sub_dir, "screenshot_interview_scheduling.png"), "PNG")
    print("  -> Saved screenshot_interview_scheduling.png")

    print("All screenshots generated successfully!")

if __name__ == "__main__":
    main()
