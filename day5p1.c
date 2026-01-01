#include <stdio.h>
#include <stdlib.h>

#define TEST 1

#ifndef TEST
#	define RSIZE 190
#endif

#ifdef TEST
#	define RSIZE 4
#endif

struct range{
	long long int top;
	long long int bot;
};

int
main(int argc, char *argv[]){
	FILE *fp;
	fp = fopen(argv[1], "r");

	struct range ranges[RSIZE];
	
	char buf[128];
	int res = 0;

	int i = 0;
	while(fgets(buf, sizeof(buf), fp) != NULL){
        if(buf[0] == '\n') break;
		
		long long int bot, top;
		if(sscanf(buf, "%lld-%lld", &bot, &top) == 2){
			ranges[i].bot = bot;
			ranges[i].top = top;
			i++;
		}
	}

	long long int ing;
	while(fgets(buf, sizeof(buf), fp) != NULL){
		if(sscanf(buf, "%lld", &ing) == 1){
			int fresh = 0;
			for(int j = 0; j < i; j++){
				if(ing >= ranges[j].bot && ing <= ranges[j].top){
					fresh = 1;
					break;
				}
			}
			if(fresh)
				res++;
		}
	}

	printf("%d\n", res);
	fclose(fp);
	return 0;
}