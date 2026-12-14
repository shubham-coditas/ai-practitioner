# Page Inventory (minimum required)

Legend: roles SA=Super Admin, AD=Admin/HR, SC=Scheduler, PN=Panel, CA=Candidate, GK=Gatekeeper, CM=Cabin Manager, HM=Hiring Manager. P1 = phase 1, P2 = phase 2.

## Public / auth (module 01)
| Page | Route | Who | Notes |
|---|---|---|---|
| Staff login | /login | all staff | email+password, SSO buttons |
| Candidate access | /candidate/access | CA | email → OTP or magic link |
| Magic link landing | /candidate/link/:token | CA | validates, creates session |
| Accept invite | /invite/:token | staff | set password |
| Forgot password | /forgot-password | staff | |
| Reset password | /reset-password/:token | staff | |
| MFA setup / verify | /mfa | SA, AD | TOTP |
| Session expired / Access denied / Not found / Error | /401 /403 /404 /500 | all | |

## Shell (module 15)
| My profile & sessions | /profile | all |
| Notification centre | /notifications | all |
| Global search | /search | by permission |
| Help / About | /help | all |

## Users & access (module 14)
| Users list / detail / invite | /admin/users | SA, AD |
| Roles list / role editor | /admin/roles | SA |

## Jobs & drives (02)
| Jobs list / editor (with round template) | /jobs | AD |
| Drives list / detail / create | /drives | AD, SC |

## Candidates (03)
| Candidates list | /candidates | SC, AD |
| Candidate detail + timeline | /candidates/:id | SC, AD, HM |
| Add / Import (CSV) + import report | /candidates/new, /candidates/import | SC |

## Availability (04)
| My availability (weekly + overrides + leave) | /me/availability | PN |
| Candidate availability submit (via link) | /candidate/availability | CA |
| Availability requests tracker | /availability/requests | SC |
| Slot finder | /schedule/find-slot | SC |

## Scheduling (05)
| Interviews list / calendar | /interviews | SC, AD |
| Interview detail (status, panel, QR, timeline, actions) | /interviews/:id | SC, AD, PN, HM |
| Schedule / reschedule dialog | modal | SC |
| My schedule | /me/schedule | PN |
| My interview (candidate view) | /candidate/interview | CA |

## Cabins (06)
| Cabins list / editor | /cabins | CM |
| Cabin booking calendar | /cabins/bookings | CM, SC |
| Live cabin board | /cabins/board | CM, SC, AD |

## Check-in / out (07)
| Gatekeeper console (scan, search, today's arrivals, no-show) | /gate | GK |
| Candidate QR / kiosk check-in | /candidate/checkin, /kiosk | CA |
| Panel interview control (check-in, start, end) | /me/interview/:id | PN |

## Auto-discard (08)
| Discard & override queue (reason form) | /discards | AD, SC |

## Feedback & summary (09, 10)
| Feedback form | /feedback/:interviewId | PN |
| Feedback pending list | /me/feedback | PN |
| Feedback form builder | /admin/feedback-forms | AD |
| Round review + AI summary + decision | /review/:interviewId | HM, AD |
| Candidate summary (all rounds) | /review/candidate/:id | HM |

## Dashboards & reports (11)
| Today dashboard | /dashboard | by role |
| Reports + CSV export | /reports | AD, SC |

## Notifications & settings (12, 13)
| Notification templates | /admin/notification-templates | SA |
| Org / drive settings | /admin/settings | SA, AD |
| Audit log | /admin/audit | SA |
