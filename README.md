# Status Monitor FPS fix (Switch)

Mình chơi mấy game port nặng trên Switch hack thì bảng đo FPS cứ đứng im ở 0 FPS hoặc đứng im ở 60 FPS , ko đo gì cả. Thoát game ra thì số mới nhảy. Đổi mấy bản Status Monitor khác vẫn bị, nên mình sửa thẳng vào bản 1.4.1+r5. Giờ ở trong game số đã nhảy bình thường.

Bạn bị giống thì thử dùng xem sao 

## Cài thế nào

Tải file **`Status-Monitor-Overlay.ovl`** ở trên là đủ, mấy file còn lại không cần.

1. Máy phải có sẵn [SaltyNX](https://github.com/masagrator/SaltyNX/releases), không có thì không đo được FPS.
2. Vào thẻ nhớ, mở `switch/.overlays/`, cất file `Status-Monitor-Overlay.ovl` cũ ra chỗ khác.
3. Chép file mới vào đó.
4. Tắt hẳn máy rồi bật lại.
5. Vào game, mở bảng FPS, chờ khoảng 10 giây.

## Lỗi do đâu

Phần đọc FPS của Status Monitor chạy ở mức ưu tiên rất thấp. Game nặng chiếm hết CPU nên nó không có lượt chạy, số cứ đứng yên. Mình nâng mức ưu tiên lên để nó chạy được trong lúc chơi.

Mình cũng tắt luôn phần tự ẩn FPS khi overlay tưởng game đã ra nền, vì nó có thể nhận nhầm.

## Lưu ý

- Mình mới thử trên một máy, có gì lạ thì mở issue giúp mình.
- Game nào không báo FPS qua SaltyNX thì vẫn không đo được.
- Ra màn hình HOME có thể vẫn thấy số FPS cũ, vào lại game là chạy tiếp.
- Cập nhật Status Monitor là mất bản sửa, phải chép lại file này.

---

# English

In heavy homebrew ports, my FPS counter was stuck at 0 or 60 and only moved after I left the game. Other Status Monitor builds did not help, so I patched 1.4.1+r5 directly. The number now updates while I play.

## Install

You only need **`Status-Monitor-Overlay.ovl`**.

1. Have [SaltyNX](https://github.com/masagrator/SaltyNX/releases) installed. FPS does not work without it.
2. On the SD card, open `switch/.overlays/` and keep a copy of your old `Status-Monitor-Overlay.ovl`.
3. Copy the new file there.
4. Power the console off completely and turn it back on.
5. Start a game, open the overlay and wait about 10 seconds.

## What was wrong

The threads that read the FPS run at a very low priority (0x3F and 0x38). Heavy ports keep the CPU busy at 0x3B, so the reading thread hardly ever gets a turn. I raised them to 0x2A.

I also turned off the check that hides the FPS when the overlay thinks the game is in the background, because it can get that wrong.

## Good to know

- I have only tried this on one console. Please open an issue if something looks off.
- Games that do not report FPS through SaltyNX still show nothing.
- The last FPS value may stay on screen on the HOME menu.
- Updating Status Monitor removes the fix.

---

**For developers:** `source-changes.patch` is the source change on top of tag `v1.4.1+r5`. `patch.py` turns the official file into this one.

Status Monitor is made by [masagrator](https://github.com/masagrator/Status-Monitor-Overlay) and [ppkantorski](https://github.com/ppkantorski/Status-Monitor-Overlay), GPL-2.0. This is an unofficial build, modified on 27 December 2026, so please do not report its problems to them.
