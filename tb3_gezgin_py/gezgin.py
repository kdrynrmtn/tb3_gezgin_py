import math

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def poz_olustur(navigator, x, y, yaw):
    poz = PoseStamped()
    poz.header.frame_id = 'map'
    poz.header.stamp = navigator.get_clock().now().to_msg()
    poz.pose.position.x = x
    poz.pose.position.y = y
    poz.pose.orientation.z = math.sin(yaw / 2.0)
    poz.pose.orientation.w = math.cos(yaw / 2.0)
    return poz


def main(args=None):
    rclpy.init(args=args)
    navigator = BasicNavigator()
    log = navigator.get_logger()

    try:
        baslangic = navigator.declare_parameter('baslangic', [0.0, 0.0, 0.0]).value
        degerler = navigator.declare_parameter('noktalar', [0.0]).value

        if len(baslangic) != 3 or len(degerler) < 15 or len(degerler) % 3 != 0:
            log.error('Parametre hatasi: baslangic 3 deger, noktalar en az 5 adet x, y, yaw olmali.')
            return

        noktalar = [degerler[i:i + 3] for i in range(0, len(degerler), 3)]

        navigator.setInitialPose(poz_olustur(navigator, *baslangic))
        navigator.waitUntilNav2Active()

        basarili = 0
        for sira, (x, y, yaw) in enumerate(noktalar, start=1):
            ad = f'Nokta {sira}/{len(noktalar)} (x={x:.2f}, y={y:.2f})'
            log.info(f'{ad} hedefine gidiliyor.')

            if not navigator.goToPose(poz_olustur(navigator, x, y, yaw)):
                log.error(f'{ad}: hedef reddedildi.')
                continue

            while not navigator.isTaskComplete():
                pass

            sonuc = navigator.getResult()
            if sonuc == TaskResult.SUCCEEDED:
                basarili += 1
                log.info(f'{ad}: BASARILI')
            elif sonuc == TaskResult.CANCELED:
                log.warn(f'{ad}: IPTAL EDILDI')
            else:
                log.error(f'{ad}: BASARISIZ')

        log.info(f'Gorev bitti: {basarili}/{len(noktalar)} noktaya ulasildi.')
    except KeyboardInterrupt:
        navigator.cancelTask()
    finally:
        navigator.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
