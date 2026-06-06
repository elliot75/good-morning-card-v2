# Calendar scope

This skill ships with lightweight built-in date knowledge so one date input is enough for common morning-card requests.

## Included directly in the helper script

- Weekday calculation for any valid Gregorian date
- Seasonal wording by month
- Fixed-date Vietnam holidays:
  - 01-01 元旦
  - 04-30 越南解放日
  - 05-01 國際勞動節
  - 09-02 越南國慶日
- Fixed-date Taiwan holidays:
  - 01-01 元旦
  - 02-28 和平紀念日
  - 04-04 兒童節
  - 04-05 清明節
  - 05-01 國際勞動節
  - 10-10 國慶日
- 2026 solar terms (24 節氣)
- Selected 2026 lunar festivals:
  - 除夕
  - 春節
  - 元宵節
  - 端午節
  - 七夕
  - 中秋節
  - 重陽節

## If the date needs unsupported holiday logic

When the helper output looks too plain or the user explicitly asks for stricter holiday accuracy:

1. Keep the helper script output as baseline.
2. Do one quick live verification before answering.
3. Preserve the required output format.

Avoid bloating the skill with giant holiday tables unless the user asks for broader coverage.
