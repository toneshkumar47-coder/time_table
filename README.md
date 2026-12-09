# Ex04 Time Table
# Date:22-10-2026
# AIM
To write a html webpage page to display your slot timetable.

# ALGORITHM
## STEP 1
Create a Django-admin Interface.

## STEP 2
Create a static folder and inert HTML code.

## STEP 3
Create a simple table using `<table>` tag in html.

## STEP 4
Add header row using `<th>` tag.

## STEP 5
Add your timetable using `<td>` tag.

## STEP 6
Execute the program using runserver command.

# PROGRAM
```
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Time Table</title>
<style>
  body { font-family: Arial, sans-serif; padding: 16px; }
  table { border-collapse: collapse; width: 100%; max-width: 900px; margin: auto; }
  th, td { border: 1px solid #333; padding: 12px 8px; text-align: center; }
  th { background: #2c3e50; color: #fff; }
  td.time { background: #ecf0f1; font-weight: bold; }
  td.free { background: #e8f8f5; color: #16a085; }
  td.lunch { background: #fdebd0; font-weight: bold; letter-spacing: 4px; }
  @media (max-width: 600px) { .wrap { overflow-x: auto; } }
</style>
</head>
<body>
<div class="wrap">
<table>
  <thead>
    <tr>
      <th>Time</th>
      <th>Monday</th>
      <th>Tuesday</th>
      <th>Wednesday</th>
      <th>Thursday</th>
      <th>Friday</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="time">8 - 10</td>
      <td>Web Application</td>
      <td>Python Class</td>
      <td>Python Class</td>
      <td>Web Application</td>
      <td>Maths</td>
    </tr>
    <tr>
      <td class="time">10 - 12</td>
      <td>BEEE</td>
      <td class="free">Free</td>
      <td class="free">Free</td>
      <td>Maths</td>
      <td>Digital Electronics</td>
    </tr>
    <tr>
      <td class="time">12 - 1</td>
      <td class="lunch" colspan="5">LUNCH</td>
    </tr>
    <tr>
      <td class="time">1 - 3</td>
      <td class="free">Free</td>
      <td>Digital Electronics</td>
      <td>EMPD</td>
      <td>EDM</td>
      <td>Computer Architecture</td>
    </tr>
    <tr>
      <td class="time">3 - 5</td>
      <td>Python Class</td>
      <td>Web Application</td>
      <td>Computer Architecture</td>
      <td></td>
      <td>EDM</td>
    </tr>
  </tbody>
</table>
</div>
</body>
</html>
```
# OUTPUT
<img width="1487" height="643" alt="exp4o1" src="https://github.com/user-attachments/assets/0273776e-0bca-4933-8afa-100a50e13439" />

# RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.
