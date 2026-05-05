import zipfile
import time
import zlib
from itertools import product

def unlock_zip():
    '''
    숫자와 소문자 알파벳 조합의 6자리 암호를 해독함[cite: 1]
    압축 데이터 오류(zlib.error) 예외 처리를 추가하여 중단 방지
    '''
    target_zip = 'emergency_storage_key.zip'
    chars = '0123456789abcdefghijklmnopqrstuvwxyz'
    
    start_time = time.time()
    print(f'해킹 시작 시간: {time.ctime(start_time)}')
    
    count = 0
    try:
        with zipfile.ZipFile(target_zip) as z_file:
            # 6자리 모든 조합 생성[cite: 1]
            for attempt in product(chars, repeat=6):
                password = ''.join(attempt)
                count += 1
                
                try:
                    # 암호 시도[cite: 1]
                    z_file.extractall(pwd=password.encode('utf-8'))
                    
                    # --- 암호 해독 성공 ---
                    end_time = time.time()
                    elapsed_time = end_time - start_time
                    
                    print(f'\n\n[성공] 암호 발견: {password}')
                    print(f'진행 시간: {elapsed_time:.2f}초')
                    
                    with open('password.txt', 'w', encoding='utf-8') as f:
                        f.write(password) # 성공 시 password.txt 저장[cite: 1]
                    return True
                    
                except (RuntimeError, zipfile.BadZipFile, zlib.error):
                    # 암호가 틀려서 발생하는 데이터 오류들은 무시하고 다음으로 진행
                    if count % 100000 == 0:
                        print(f'해킹 진행 중... {count}회 시도 중', end='\r')
                    continue
                    
    except FileNotFoundError:
        print(f'에러: {target_zip} 파일을 찾을 수 없습니다.[cite: 1]')
    except Exception as e:
        print(f'\n기타 오류 발생: {e}')
        
    return False

if __name__ == '__main__':
    unlock_zip()