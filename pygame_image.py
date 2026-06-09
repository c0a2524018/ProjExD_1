import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg")
    bg_img2 = pg.transform.flip(bg_img, True, False) #練習8 2枚目のSurfaceの左右反転
    kk_img = pg.image.load("fig/3.png") #練習3 こうかとん画像の読み込み
    kk_img = pg.transform.flip(kk_img, True, False) #練習3 こうかとんの左右反転
    kk_rct = kk_img.get_rect() #練習10-1 こうかとんRectの取得
    kk_rct.center = 300, 200 #練習10-2 こうかとんRecctに中心座標を設定


    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return
        
        key_lst = pg.key.get_pressed() #練習10-3 全てのキーの押下状態の取得
        
        kk_rct.move_ip(-1, 0)

        if key_lst[pg.K_UP]: #上矢印キーを押したら
            kk_rct.move_ip(0, -1) #上に移動
        if key_lst[pg.K_DOWN]: #下矢印キーを押したら
            kk_rct.move_ip(0, +1) #下に移動
        if key_lst[pg.K_LEFT]: #左矢印キーを押したら
            kk_rct.move_ip(-1, 0) #左に移動
        if key_lst[pg.K_RIGHT]: #右矢印キーを押したら
            kk_rct.move_ip(+2, 0) #右に移動
        
        
        x = tmr%3200
        screen.blit(bg_img, [-x, 0]) #練習5 背景を右から左に動かす
        screen.blit(bg_img2, [-x+1600, 0]) #練習7 2枚目Surface構築
        screen.blit(bg_img, [-x+3200, 0]) #練習9 3枚目のSurface構築
        screen.blit(kk_img, kk_rct) #練習4 こうかとんの位置指定
        pg.display.update()
        tmr += 1        
        clock.tick(200)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()