#include <stdio.h>
#include <stdint.h>
#define ROL(x,n) (((x)<<(n))|((x)>>(64-(n))))

int main(void){
    unsigned char enc[]={0xfd,0x55,0x34,0x81,0xfe,0x2e,0x17,0x86,0x73,0xc8,0xe7,0x92,0x5d,0xa0,0x46,
        0x34,0xf0,0x37,0xc5,0xcb,0xfc,0x63,0xc3,0xe6,0x75,0xb8,0xa3,0xd7,0x8a};
    for(uint32_t m=0;m<(1u<<24);m++){
        char s[25]={0};
        uint64_t h=0x1d2f3e4c5b6a7980ULL;
        for(int i=0;i<24;i++){
            s[i]=(m>>i&1)?'B':'H';
            h=ROL(h^(unsigned char)s[i],13)*0x100000001b3ULL^0xc0ffee15deadbeefULL;
        }
        if(h!=0xfcf7b473390e941dULL) continue;
        uint64_t g=0xa5a5a5a5deadc0deULL,k=0;
        for(int i=0;i<24;i++){
            uint64_t d=((unsigned char)s[i]^g)*0xff51afd7ed558ccdULL;
            g=d^(d>>29);
        }
        printf("%s\n",s);
        for(int i=0;i<29;i++){
            if(!(i&7)){ k=g; g=ROL(g,7)*0x2545f4914f6cdd1dULL; }
            putchar(enc[i]^((k>>(8*(i&7)))&255));
        }
        putchar('\n');
    }
    return 0;
}
