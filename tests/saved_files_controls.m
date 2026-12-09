/* Exercise the production actions using unattached Cocoa controls. */
#define main deployer_app_main
#import "../source/WindowsDeployer.m"
#undef main

int main(void) {
    NSAutoreleasePool *pool = [[NSAutoreleasePool alloc] init];
    DeployerUI *ui = [[[DeployerUI alloc] init] autorelease];
    NSView *box = [[[NSView alloc] initWithFrame:NSZeroRect] autorelease];
    NSView *rows = [[[NSView alloc] initWithFrame:NSZeroRect] autorelease];
    [box addSubview:rows];
    NSButton *first = [ui button:@"One" frame:NSZeroRect action:NULL];
    NSButton *second = [ui button:@"Two" frame:NSZeroRect action:NULL];
    [first setButtonType:NSSwitchButton];
    [second setButtonType:NSSwitchButton];
    [first setTag:800]; [second setTag:801];
    [rows addSubview:first]; [rows addSubview:second];
    NSButton *select = [ui button:@"Select all" frame:NSZeroRect action:@selector(setAllSavedFiles:)];
    NSButton *clear = [ui button:@"Unselect all" frame:NSZeroRect action:@selector(setAllSavedFiles:)];
    [select setTag:798]; [clear setTag:799];
    [box addSubview:select]; [box addSubview:clear];
    NSButton *review = [ui button:@"Review" frame:NSZeroRect action:NULL];
    [ui setValue:review forKey:@"choiceContinue"];
    [ui setAllSavedFiles:select];
    if ([first state]!=NSOnState || [second state]!=NSOnState || ![review isEnabled]) return 1;
    [first setState:NSOffState]; [ui savedFilesChanged:first];
    if (![review isEnabled]) return 2;
    [ui setAllSavedFiles:clear];
    if ([first state]!=NSOffState || [second state]!=NSOffState || [review isEnabled]) return 3;
    [pool drain];
    return 0;
}
