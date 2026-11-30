import os
import re
from PIL import Image, ImageDraw, ImageFont

# Theme Colors (VS Code Dark+ Style)
BG_COLOR = (30, 30, 30)         # #1E1E1E
HEADER_BG = (45, 45, 45)       # #2D2D2D
BORDER_COLOR = (60, 60, 60)    # #3C3C3C
GUTTER_COLOR = (110, 118, 129) # #6E7681
TAB_BG = (30, 30, 30)
TEXT_DEFAULT = (212, 212, 212) # #D4D4D4

# Syntax Highlight Colors
C_KEYWORD = (86, 156, 214)     # #569CD6 (blue: const, let, async, await, function, return, if)
C_CONTROL = (197, 134, 192)    # #C586C0 (purple: if, else, return, try, catch, for)
C_STRING = (206, 145, 120)     # #CE9178 (orange/brown: "string")
C_NUMBER = (181, 206, 168)     # #B5CEA8 (mint green: 45, 20, 0)
C_COMMENT = (106, 153, 85)     # #6A9955 (green: // comment)
C_FUNC = (220, 220, 170)       # #DCDCAA (yellow: calculateJobMatch)
C_TYPE = (78, 201, 176)        # #4EC9B0 (cyan: User, Job, Application)
C_VARIABLE = (156, 220, 254)   # #9CDCFE (light blue: reqSkill, student)

FONT_PATH = "/System/Library/Fonts/Menlo.ttc"

def get_mono_font(size, bold=False):
    idx = 1 if bold else 0
    try:
        return ImageFont.truetype(FONT_PATH, size, index=idx)
    except Exception:
        try:
            return ImageFont.truetype("/System/Library/Fonts/Monaco.ttf", size)
        except Exception:
            return ImageFont.load_default()

KEYWORDS = {"const", "let", "var", "async", "await", "function", "new", "typeof", "of", "in"}
CONTROLS = {"if", "else", "return", "try", "catch", "for", "while", "continue", "break"}
TYPES = {"User", "Job", "Application", "AutoApplySettings", "Notification", "Math", "Date", "Array", "Set", "Number", "String", "Boolean"}

def tokenize_line(line):
    tokens = []
    # Check for comment
    comment_idx = line.find("//")
    code_part = line if comment_idx == -1 else line[:comment_idx]
    comment_part = "" if comment_idx == -1 else line[comment_idx:]

    # Regex to extract words, strings, numbers, punctuation
    pattern = r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`[^`]*`|\b\d+(?:\.\d+)?\b|\b[A-Za-z_$][A-Za-z0-9_$]*\b|[^\s\w])|\s+'
    
    matches = list(re.finditer(pattern, code_part))
    for m in matches:
        text = m.group()
        if not text:
            continue
        if text.startswith(('"', "'", '`')):
            tokens.append((text, C_STRING))
        elif re.match(r'^\d+(?:\.\d+)?$', text):
            tokens.append((text, C_NUMBER))
        elif text in KEYWORDS:
            tokens.append((text, C_KEYWORD))
        elif text in CONTROLS:
            tokens.append((text, C_CONTROL))
        elif text in TYPES:
            tokens.append((text, C_TYPE))
        elif text.endswith("(") or (tokens and tokens[-1][0] in {"function", "def"}):
            tokens.append((text, C_FUNC))
        elif text.isidentifier() and not text.isupper():
            tokens.append((text, C_VARIABLE))
        else:
            tokens.append((text, TEXT_DEFAULT))

    if comment_part:
        tokens.append((comment_part, C_COMMENT))

    return tokens

def render_code_window(file_name, code_lines, start_line_num=1):
    w, h = 1350, 720
    img = Image.new("RGB", (w, h), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Window Chrome Header
    draw.rectangle([0, 0, w, 40], fill=HEADER_BG)
    draw.line([0, 40, w, 40], fill=BORDER_COLOR, width=1)

    # Traffic light dots
    draw.ellipse([16, 14, 28, 26], fill=(255, 95, 86))
    draw.ellipse([36, 14, 48, 26], fill=(255, 189, 46))
    draw.ellipse([56, 14, 68, 26], fill=(39, 201, 63))

    # Active Tab
    tab_w = 260
    draw.rectangle([80, 5, 80 + tab_w, 40], fill=TAB_BG)
    draw.line([80, 5, 80, 40], fill=BORDER_COLOR, width=1)
    draw.line([80 + tab_w, 5, 80 + tab_w, 40], fill=BORDER_COLOR, width=1)
    # Highlight strip on top of tab
    draw.line([80, 5, 80 + tab_w, 5], fill=(20, 90, 66), width=2)

    font_tab = get_mono_font(12, bold=True)
    draw.text((105, 14), f"JS  {file_name}", fill=(220, 220, 220), font=font_tab)

    # Gutter
    gutter_w = 65
    draw.rectangle([0, 41, gutter_w, h], fill=(33, 33, 33))
    draw.line([gutter_w, 41, gutter_w, h], fill=BORDER_COLOR, width=1)

    font_code = get_mono_font(14)
    line_h = 24
    cur_y = 56

    for idx, line in enumerate(code_lines):
        line_num = str(start_line_num + idx)
        # Line number
        draw.text((gutter_w - 18 - len(line_num)*9, cur_y), line_num, fill=GUTTER_COLOR, font=font_code)

        # Code tokens
        cur_x = gutter_w + 18
        tokens = tokenize_line(line)
        for token_text, color in tokens:
            draw.text((cur_x, cur_y), token_text, fill=color, font=font_code)
            cur_x += len(token_text) * 8.4

        cur_y += line_h
        if cur_y > h - 30:
            break

    # Outer border
    draw.rectangle([0, 0, w - 1, h - 1], outline=BORDER_COLOR, width=1)
    return img


# =========================================================================
# CODE SNIPPETS
# =========================================================================

CODE_JOB_MATCHER = [
    "/**",
    " * AI Job Matching Engine — Multi-Factor Compatibility Evaluation",
    " * Weights: Skills (45%), CGPA (20%), Role (15%), Experience (10%), Location (10%)",
    " */",
    "function calculateJobMatch(student, job) {",
    "  const profile = student?.profile || {};",
    "  const studentSkills = (profile.skills || []).map(normalize);",
    "  const jobSkills = extractJobSkills(job);",
    "  const reasons = [];",
    "",
    "  // 1. Technical Skills Overlap (Weight: 45 points)",
    "  const matchingSkills = [];",
    "  const missingSkills = [];",
    "  jobSkills.forEach((reqSkill) => {",
    "    const match = studentSkills.some((s) => s === reqSkill || s.includes(reqSkill));",
    "    if (match) matchingSkills.push(reqSkill);",
    "    else missingSkills.push(reqSkill);",
    "  });",
    "  const skillRatio = jobSkills.length > 0 ? matchingSkills.length / jobSkills.length : 1;",
    "  const skillScore = Math.round(skillRatio * 45);",
    "",
    "  // 2. CGPA & Academic Standing (Weight: 20 points)",
    "  const studentCgpa = Number(profile.cgpa || 7.5);",
    "  const requiredCgpa = Number(job.requiredCgpa || 6.0);",
    "  const cgpaScore = studentCgpa >= requiredCgpa ? 20 : Math.max(0, 20 - (requiredCgpa - studentCgpa) * 15);",
    "",
    "  // 3. Role & Experience Alignment (Weight: 25 points)",
    "  const roleScore = evaluateRoleRelevance(profile.preferredRole, job.title); // 15 pts",
    "  const expScore = profile.experienceYears >= job.experienceLevel ? 10 : 5;   // 10 pts",
    "  const locScore = evaluateLocationPreference(profile.preferredLocation, job.location); // 10 pts",
    "",
    "  const totalScore = Math.min(100, Math.round(skillScore + cgpaScore + roleScore + expScore + locScore));",
    "  return { matchScore: totalScore, matchingSkills, missingSkills, eligibilityStatus: totalScore >= 70 ? 'Eligible' : 'Ineligible' };",
    "}",
]

CODE_AUTO_APPLY = [
    "/**",
    " * Autonomous Auto Apply Routine — Triggered on Job Publication & On-Demand",
    " */",
    "async function runAutoApplyForJob(jobId) {",
    "  const job = await Job.findById(jobId).populate('company', 'name location');",
    "  if (!job) return { success: false, appliedCount: 0 };",
    "",
    "  // Query all students with [ENABLE AUTO APPLY] activated",
    "  const activeSettings = await AutoApplySettings.find({ enabled: true }).populate('student');",
    "  let appliedCount = 0;",
    "",
    "  for (const settings of activeSettings) {",
    "    const student = settings.student;",
    "    if (!student || student.role !== 'student') continue;",
    "",
    "    // Reset daily application limit on new calendar day",
    "    if (!isSameDay(settings.lastAppliedDate, new Date())) {",
    "      settings.applicationsCountToday = 0;",
    "      settings.lastAppliedDate = new Date();",
    "    }",
    "    if (settings.applicationsCountToday >= settings.maxApplicationsPerDay) continue;",
    "",
    "    // Evaluate candidate eligibility & compatibility score",
    "    if (student.profile?.cgpa < settings.minCgpa) continue;",
    "    const matchResult = calculateJobMatch(student, job);",
    "    if (matchResult.matchScore < settings.minMatchScore) continue;",
    "",
    "    // Create Application record with atomic quota increment",
    "    const application = await Application.create({",
    "      job: job._id,",
    "      applicant: student._id,",
    "      status: 'Applied Automatically',",
    "      applicationMethod: 'Automatic',",
    "      matchScore: matchResult.matchScore,",
    "      matchBreakdown: matchResult",
    "    });",
    "    settings.applicationsCountToday += 1;",
    "    await settings.save();",
    "    await dispatchNotification(student._id, 'auto_apply', `Applied to ${job.title} at ${job.company.name}`);",
    "    appliedCount++;",
    "  }",
    "  return { success: true, appliedCount };",
    "}",
]

CODE_INTERVIEWS = [
    "/**",
    " * Smart Interview Coordination — Recruiter Dispatch & Student Lifecycle Response",
    " */",
    "exports.createInterviewInvitation = async (req, res) => {",
    "  const { applicationId, interviewDate, interviewTime, interviewMode, meetingLinkOrLocation, round, message } = req.body;",
    "  const application = await Application.findById(applicationId).populate('job applicant company');",
    "",
    "  const interview = await Interview.create({",
    "    application: applicationId,",
    "    job: application.job._id,",
    "    company: application.company._id,",
    "    student: application.applicant._id,",
    "    recruiter: req.user._id,",
    "    round: round || 'Technical Round',",
    "    interviewDate, interviewTime,",
    "    interviewMode: interviewMode || 'Online',",
    "    meetingLinkOrLocation,",
    "    message,",
    "    status: 'Invited'",
    "  });",
    "",
    "  application.status = 'Interview Requested';",
    "  await application.save();",
    "  await sendNotification(application.applicant._id, 'interview_invite', `Interview Request for ${application.job.title}`);",
    "  res.status(201).json({ success: true, interview });",
    "};",
    "",
    "exports.respondToInterview = async (req, res) => {",
    "  const { action, proposedDate, proposedTime, reason } = req.body;",
    "  const interview = await Interview.findById(req.params.id);",
    "",
    "  if (action === 'accept') {",
    "    interview.status = 'Accepted';",
    "    await Application.findByIdAndUpdate(interview.application, { status: 'Interview Scheduled' });",
    "  } else if (action === 'reschedule') {",
    "    interview.status = 'Rescheduled';",
    "    interview.proposedDate = proposedDate;",
    "    interview.proposedTime = proposedTime;",
    "    interview.rescheduleReason = reason;",
    "  }",
    "  await interview.save();",
    "  res.json({ success: true, message: `Interview updated: ${action}`, interview });",
    "};",
]

def main():
    root_dir = "/Users/satyam/Documents/campusconnect"
    out_dir = os.path.join(root_dir, "docs/images")
    sub_dir = os.path.join(root_dir, "campusconnect/docs/images")

    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(sub_dir, exist_ok=True)

    print("Generating code screenshots in VS Code Dark+ styling...")

    img1 = render_code_window("jobMatcher.js", CODE_JOB_MATCHER, start_line_num=50)
    img1.save(os.path.join(out_dir, "code_job_matcher.png"), "PNG")
    img1.save(os.path.join(sub_dir, "code_job_matcher.png"), "PNG")
    print("  -> Saved code_job_matcher.png")

    img2 = render_code_window("autoApplyService.js", CODE_AUTO_APPLY, start_line_num=20)
    img2.save(os.path.join(out_dir, "code_auto_apply.png"), "PNG")
    img2.save(os.path.join(sub_dir, "code_auto_apply.png"), "PNG")
    print("  -> Saved code_auto_apply.png")

    img3 = render_code_window("interviewController.js", CODE_INTERVIEWS, start_line_num=15)
    img3.save(os.path.join(out_dir, "code_interview_controller.png"), "PNG")
    img3.save(os.path.join(sub_dir, "code_interview_controller.png"), "PNG")
    print("  -> Saved code_interview_controller.png")

    print("All code screenshots generated successfully!")

if __name__ == "__main__":
    main()
