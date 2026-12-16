---
layout: default
title: Capstone Graphic Simulations
---

# Capstone Graphic Simulations

*Part of the [Capstone 2.0 Glossary & Guidance](/capstone/).*

Four small pixel-art simulations built for MANAGMNT 494BI, Business Strategy and Policy, at the Isenberg School of Management. Students run companies in the Capsim *Capstone* simulation; these pages show, with toggles and sliders, the economics behind four decisions that sink more teams than any competitor does. Each runs in the browser, works offline once loaded, and sends nothing anywhere.

The presets load Round 2 (2028) results from both class industries (the 1:25 and 2:30 sections); pick one under **Industry data**. Company names are Capstone's standard names (Andrews, Baldwin, Chester and so on), not students. Every number can be changed.

---

## 1. The Second Shift

**Plant and production economics.** A factory makes one sensor; pick any team's product, Low End first. Set price, production, automation and capacity, and watch what happens: past first-shift capacity, night falls, a second shift arrives, and every extra unit costs 50% more in labor. Raise automation and the line workers turn into robot arms as labor cost per unit falls. Unsold units pile up in the warehouse. The controller at the desk smiles when the plant makes money and sweats when it doesn't, and the board behind them shows the cash tied up in new inventory. Below the plant, a planning table takes the sales you expect and the inventory on hand and shows the size of plant that keeps utilization inside a target range, beside this round's capacity and the capacity already bought for next round, with the cost of buying the difference or the proceeds of selling the excess.

*The lesson:* low price is not low cost, and profit is not cash.


[Open The Second Shift](the-second-shift.html)

![The Second Shift: a pixel factory running a second shift, an overflowing warehouse, and the controller's profit board](/assets/capstone/the-second-shift.png)

---

## 2. Spreading the Overhead

**Economies of scale.** A head office with three rooms: Sales (Distribution), Promo (Advertising), and Administration (Office Jobs Inc., with the CEO). Enter one product's sales and promotion budgets, then drag the sales-volume slider. The rooms stay the same size; the cost each one adds per unit, and its share of the price, shrinks as volume grows. A chart marks the break-even volume.

*The lesson:* a low price only works with the volume to carry the fixed costs.

[Open Spreading the Overhead](spreading-the-overhead.html)

![Spreading the Overhead: three office rooms showing sales, promotion and administration cost per unit](/assets/capstone/spreading-the-overhead.png)

---

## 3. Big Al Comes Calling

**Inventory, debt and the ability to invest.** A four-year projection for one company: inventory build or release, plant spending, bond and stock issues, and the current debt that falls due every January 1. When the cash runs out, Big Al, Capstone's emergency lender, arrives at the door with his checkbook and a 7.5% penalty, and his loan becomes next year's debt. Watch the debt tower rise, interest climb, and the room to invest shrink. The projection also shows leverage (total assets ÷ equity) for the starting year and each of the four years, against the band that earns full scorecard points. A dividend and a stock buyback, each held to Capstone's limit, are the two controls that bring leverage back up once profit has pulled it below the band.

*The lesson:* losses and unsold inventory compound through the balance sheet, and the firm that survives early losses may be the one that kept the ability to finance itself.

[Open Big Al Comes Calling](big-al-comes-calling.html)

![Big Al Comes Calling: a debt tower, the bank's January 1 bill, and Big Al at the door](/assets/capstone/big-al-comes-calling.png)

---

## 4. The Demand Whiteboard

**Customer demand in one segment.** A marketing room for one product. On the wall, a perceptual map shows the product, its rivals and the segment's ideal spot; beside it, the four buying criteria (positioning, age, price, MTBF) with their importance, and the product's awareness and accessibility. Below the room, a segment sheet has one row for every product in the segment: its December customer score from the Courier, the price you expect it to charge next year, whether you expect it to be revised, and how many units it can supply. Move your own product's performance, size, age, MTBF, price, budgets and production order, and the sheet shows each product's demand for the coming year, what it sells, and who runs out of stock.

*The lesson:* demand is a share of what customers in a segment buy, and every team is competing for that same share. Each product earns its share by meeting the segment's criteria better than its rivals do, and a product that cannot supply its buyers hands them to its rivals.

The estimate starts from each product's December customer score and carries it through the coming year: the price range falls, the ideal spot drifts and the product ages. The changes are sized by a score formula reverse-engineered from the Industry Conditions Report and the class Couriers. Tested on Rounds 4 to 7 of both class industries, with the next year's actual prices filled in, it missed a product's demand by about 5% in the typical case and by about 14% in the Low End. It is a teaching model, not Capsim's demand engine.

[Open The Demand Whiteboard](the-demand-whiteboard.html)

![The Demand Whiteboard: a perceptual map, the buying-criteria meters, the marketing VP's demand estimate, and the segment sheet with one row per product](/assets/capstone/the-demand-whiteboard.png)

---

**New rounds.** Each page has a **Load .xlsx** button that reads Capsim Courier workbooks in your browser; nothing is uploaded. Load this round's workbook and every company's and product's actual numbers fill the presets (*The Demand Whiteboard* needs only this round's). For *The Second Shift* and *Spreading the Overhead*, also load last round's workbook: it supplies the automation and capacity in effect this round, which the labour and depreciation figures need.

**One upload for all four.** A workbook loaded on one page is kept in your browser, on your own device, and the other three pages open with it; each page links to the others. A line under the Load button names the file being kept, and its **Forget** button removes it and returns every page to the sample data.

**About the numbers.** The labor, capacity, automation, financing and emergency-loan rules follow the *Capstone* team and administrator guides. Where the guides do not publish an exact formula, the pages use labeled estimates (the interest-rate curve, per-product depreciation). The "Max Invest" limit in *Big Al Comes Calling* was checked against a live Capsim decision screen: 80% of net plant and equipment, less long-term debt, plus 20% of shares at the current share price, plus cash on hand. They are teaching models for direction and scale, not replicas of the simulation's engine; the Capstone decision screens remain the authority.

*Built October 31, 2026 (The Demand Whiteboard, November 2; segment sheet added December 10), by Matthew D. Langenkamp with Thea.*
