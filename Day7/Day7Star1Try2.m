%% It might not show, but I have used matlab before.
%% This is the first time I used Octave (GNU MatLab clone). Should be the same.
text = fileread('input');
extractedVariables = regexp(text,'([A-Z]{1,})','match'); %% Non-unique
ourLinearSpace = unique(extractedVariables);
lines = strsplit(text, "\n");
 
bx = [];
by = [];
A = [];
for k = 1:numel(lines)
	line = lines{k};
	lineVar = regexp(line,'([A-Z]{1,})','match');
	lenVar = length(lineVar);
	x = [0];
	y = [0];
	row = zeros(1,length(ourLinearSpace));
	if lenVar == 1	
		coords = regexp(line, '\d+', 'match');
		x = str2double(coords{1});
		y = str2double(coords{2});
		row(find(strcmp(ourLinearSpace, lineVar{1}))) = 1;
	end
	if lenVar == 2
		delta = regexp(line, '[+-]\d+', 'match');
		x = str2double(delta{1});
		y = str2double(delta{2});
		row(find(strcmp(ourLinearSpace, lineVar{1}))) = 1;
		row(find(strcmp(ourLinearSpace, lineVar{2}))) = -1;
	end
	if lenVar == 3
		row(find(strcmp(ourLinearSpace, lineVar{1}))) = 2;
		row(find(strcmp(ourLinearSpace, lineVar{2}))) = -1;
		row(find(strcmp(ourLinearSpace, lineVar{3}))) = -1;
	end
	bx = [bx;x];
	by = [by;y];
	A = [A;row];
end

ansX = A\bx;
ansY = A\by;

varToFind = "SHOVEL"

disp(ansX(find(strcmp(ourLinearSpace, varToFind))))
disp(ansY(find(strcmp(ourLinearSpace,  varToFind))))
