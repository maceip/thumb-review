import type * as React from 'react';
export type Hue = 'sky' | 'mint' | 'sun' | 'lilac' | 'clay' | 'rose';
export type IconName = 'plus' | 'minus' | 'check' | 'close' | 'chevron-right' | 'chevron-left' | 'chevron-down' | 'arrow-up' | 'arrow-right' | 'arrow-left' | 'arrow-down' | 'shield' | 'terminal' | 'mic' | 'stop' | 'play' | 'pause' | 'search' | 'spark' | 'undo' | 'more' | 'clock' | 'lock' | 'bell' | 'edit' | 'trash' | 'link' | 'doc' | 'code' | 'inbox' | 'video' | 'chart' | 'chat' | 'camera' | 'home' | 'user' | 'scissors' | 'swap' | 'share' | 'alert' | 'grip';
export interface ButtonProps { variant?: 'primary' | 'secondary' | 'ghost' | 'glass' | 'critical'; size?: 'sm' | 'md' | 'lg' | 'xl'; block?: boolean; icon?: IconName; trailingIcon?: IconName; iconOnly?: boolean; done?: string; sync?: string; choice?: string; disabled?: boolean; onClick?: () => void; children?: React.ReactNode }
export declare function Button(props: ButtonProps): React.ReactElement;
export interface ChipProps { selected?: boolean; single?: boolean; suggest?: boolean; removable?: boolean; size?: 'sm' | 'md'; icon?: IconName; onClick?: () => void; onRemove?: () => void; children?: React.ReactNode }
export declare function Chip(props: ChipProps): React.ReactElement;
export interface TagProps { tone?: 'neutral' | 'hue' | Hue | 'ink' | 'critical' | 'veil'; dot?: boolean; icon?: IconName; children?: React.ReactNode }
export declare function Tag(props: TagProps): React.ReactElement;
export interface IconProps { name: IconName; size?: number; strokeWidth?: number }
export declare function Icon(props: IconProps): React.ReactElement;
export interface CardProps { tone?: 'plain' | 'wash' | 'ink' | 'hue' | Hue; soft?: boolean; flush?: boolean; stream?: boolean; children?: React.ReactNode }
export declare function Card(props: CardProps): React.ReactElement;
export interface ListProps { tone?: 'plain' | 'wash' | 'ghost'; children?: React.ReactNode }
export declare function List(props: ListProps): React.ReactElement;
export interface ListRowProps { title: React.ReactNode; subtitle?: string; value?: string; chevron?: boolean; icon?: IconName; avatar?: string; index?: string; selected?: boolean; pick?: boolean; tone?: 'ink'; muted?: boolean; strike?: boolean; mono?: boolean; static?: boolean; onClick?: () => void; children?: React.ReactNode }
export declare function ListRow(props: ListRowProps): React.ReactElement;
export interface OptionCardsProps { options: string | string[]; value?: string; choice?: string; tone?: 'hue' | Hue; label?: string; onChange?: (name: string) => void }
export declare function OptionCards(props: OptionCardsProps): React.ReactElement;
export interface StepperProps { value?: number; label?: string; min?: number; max?: number; onChange?: (value: number) => void }
export declare function Stepper(props: StepperProps): React.ReactElement;
export interface CheckProps { checked?: boolean; label?: string; meta?: string; note?: string; strike?: boolean; onChange?: (checked: boolean) => void }
export declare function Check(props: CheckProps): React.ReactElement;
export interface SwitchProps { checked?: boolean; label?: string; onChange?: (checked: boolean) => void }
export declare function Switch(props: SwitchProps): React.ReactElement;
export interface SegmentedProps { options: string | string[]; value?: string; block?: boolean; size?: 'sm' | 'md'; onChange?: (value: string) => void }
export declare function Segmented(props: SegmentedProps): React.ReactElement;
export interface SliderProps { value?: number; label?: string; tone?: 'hue' | Hue; onChange?: (value: number) => void }
export declare function Slider(props: SliderProps): React.ReactElement;
export interface ProgressProps { value: number; tone?: 'hue' | Hue; label?: string }
export declare function Progress(props: ProgressProps): React.ReactElement;
export interface BubbleProps { tone?: 'hue' | Hue; children?: React.ReactNode }
export declare function Bubble(props: BubbleProps): React.ReactElement;
export interface ComposerProps { placeholder?: string; value?: string; listening?: boolean; busy?: boolean; onSend?: (text: string) => void }
export declare function Composer(props: ComposerProps): React.ReactElement;
export interface TabBarProps { items: string | { icon?: IconName; label: string }[]; active?: string; rail?: boolean }
export declare function TabBar(props: TabBarProps): React.ReactElement;
export interface SheetProps { floating?: boolean; children?: React.ReactNode }
export declare function Sheet(props: SheetProps): React.ReactElement;
export interface AvatarProps { initials?: string; size?: 'sm' | 'md' | 'lg'; tone?: 'hue' | Hue | 'none' }
export declare function Avatar(props: AvatarProps): React.ReactElement;
export interface EyebrowProps { children?: React.ReactNode }
export declare function Eyebrow(props: EyebrowProps): React.ReactElement;
export interface StatProps { value: string | number; unit?: string; label?: string; children?: React.ReactNode }
export declare function Stat(props: StatProps): React.ReactElement;
export interface SkeletonProps { lines?: string | number[] }
export declare function Skeleton(props: SkeletonProps): React.ReactElement;
export interface WaveformProps { fill?: boolean; paused?: boolean; sync?: string; bars?: number; height?: number; live?: boolean }
export declare function Waveform(props: WaveformProps): React.ReactElement;
export interface MiniBarsProps { values: string | number[]; selected?: number; height?: number; tone?: 'hue' | Hue; label?: string }
export declare function MiniBars(props: MiniBarsProps): React.ReactElement;
export interface SparklineProps { values: string | number[]; width?: number; height?: number; tone?: 'hue' | Hue; label?: string }
export declare function Sparkline(props: SparklineProps): React.ReactElement;
export interface MediaProps { ratio?: string; height?: number; label?: string; play?: boolean; tone?: 'hue' | Hue | 'none'; children?: React.ReactNode }
export declare function Media(props: MediaProps): React.ReactElement;
export interface LiveActivityProps { wave?: boolean; control?: 'stop' | 'pause'; time?: number; size?: 'lg'; pausedTitle?: string; sync?: string; onToggle?: (running: boolean) => void; title: string; detail?: string; material?: 'ink' | 'glass'; tone?: 'hue' | Hue; children?: React.ReactNode }
export declare function LiveActivity(props: LiveActivityProps): React.ReactElement;
export interface FieldProps { label?: string; value?: string; placeholder?: string; multiline?: boolean }
export declare function Field(props: FieldProps): React.ReactElement;
export interface ToastProps { action?: string; onAction?: () => void; children?: React.ReactNode }
export declare function Toast(props: ToastProps): React.ReactElement;
export interface GlassProps { strong?: boolean; pad?: boolean; radius?: 'full' | 'inherit'; lens?: 'on' | 'off'; children?: React.ReactNode }
export declare function Glass(props: GlassProps): React.ReactElement;
export interface TopBarProps { title: string; subtitle?: string; actions?: string | string[]; back?: IconName | 'none'; backLabel?: string; floating?: boolean; large?: boolean; onBack?: () => void; children?: React.ReactNode }
export declare function TopBar(props: TopBarProps): React.ReactElement;
export interface ToolbarProps { items: string | string[]; active?: string; primary?: string; primaryIcon?: IconName; onSelect?: (label: string) => void; onPrimary?: () => void; children?: React.ReactNode }
export declare function Toolbar(props: ToolbarProps): React.ReactElement;
export interface MenuProps { items: string | string[]; onSelect?: (label: string) => void }
export declare function Menu(props: MenuProps): React.ReactElement;
export interface ApprovalCardProps { title: string; agent?: string; command?: string; facts?: string | string[]; risk?: 'low' | 'medium' | 'high'; riskLabel?: string; hold?: boolean; approve?: string; deny?: string; state?: 'waiting' | 'approved' | 'denied'; tone?: 'hue' | Hue; icon?: IconName; onApprove?: () => void; onDeny?: () => void; children?: React.ReactNode }
export declare function ApprovalCard(props: ApprovalCardProps): React.ReactElement;
export interface DiffProps { file: string; lines: string | string[]; added?: number; removed?: number; children?: React.ReactNode }
export declare function Diff(props: DiffProps): React.ReactElement;
export interface ScrubberProps { start?: number; end?: number; at?: number; frames?: number; startLabel?: string; endLabel?: string; tone?: 'hue' | Hue; label?: string; onChange?: (at: number) => void }
export declare function Scrubber(props: ScrubberProps): React.ReactElement;
export interface DialogProps { title: string; icon?: IconName; confirm?: string; cancel?: string; tone?: 'critical'; onConfirm?: () => void; onCancel?: () => void; children?: React.ReactNode }
export declare function Dialog(props: DialogProps): React.ReactElement;
export interface SwipeRowProps { title: React.ReactNode; subtitle?: string; icon?: IconName; avatar?: string; value?: string; leading?: string; trailing?: string; open?: 'leading' | 'trailing'; onSwipe?: (side: 'leading' | 'trailing') => void; children?: React.ReactNode }
export declare function SwipeRow(props: SwipeRowProps): React.ReactElement;
export interface ScreenProps { tone?: 'hue' | Hue; theme?: 'light' | 'dark'; time?: string; live?: string; liveIcon?: IconName; back?: number; width?: number; height?: number; children?: React.ReactNode }
export declare function Screen(props: ScreenProps): React.ReactElement;
export interface LiveUpdateProps { variant?: 'card' | 'chip'; title?: string; text?: string; app?: string; time?: string; icon?: IconName; segments?: string | number[]; progress?: number; actions?: string | string[]; tone?: 'hue' | Hue; children?: React.ReactNode }
export declare function LiveUpdate(props: LiveUpdateProps): React.ReactElement;
export interface LogoProps { variant?: 'wordmark' | 'mark' | 'icon' | 'ink' | 'mono'; size?: number; tone?: 'hue' | Hue | 'system' }
export declare function Logo(props: LogoProps): React.ReactElement;
export interface EmptyArtProps { kind: 'code' | 'writing' | 'inbox' | 'video' | 'data' | 'talk' | 'offline' | 'done'; size?: number; align?: 'start'; tone?: 'hue' | Hue; label?: string }
export declare function EmptyArt(props: EmptyArtProps): React.ReactElement;
export interface WidgetProps { size?: '2x2' | '4x2' | '4x1'; title?: string; text?: string; value?: string; label?: string; progress?: number; actions?: string | string[]; ask?: string; app?: string; tone?: 'hue' | Hue | 'system'; children?: React.ReactNode }
export declare function Widget(props: WidgetProps): React.ReactElement;
export interface QuickTileProps { label: string; state?: string; icon?: IconName; on?: boolean; small?: boolean; tone?: 'hue' | Hue | 'system' }
export declare function QuickTile(props: QuickTileProps): React.ReactElement;
export interface TransitionProps { kind?: 'forward' | 'back' | 'up' | 'fade' | 'grow'; height?: number; children?: React.ReactNode }
export declare function Transition(props: TransitionProps): React.ReactElement;
declare global { interface Window { Thumb: { Button: typeof Button; Chip: typeof Chip; Tag: typeof Tag; Icon: typeof Icon; Card: typeof Card; List: typeof List; ListRow: typeof ListRow; OptionCards: typeof OptionCards; Stepper: typeof Stepper; Check: typeof Check; Switch: typeof Switch; Segmented: typeof Segmented; Slider: typeof Slider; Progress: typeof Progress; Bubble: typeof Bubble; Composer: typeof Composer; TabBar: typeof TabBar; Sheet: typeof Sheet; Avatar: typeof Avatar; Eyebrow: typeof Eyebrow; Stat: typeof Stat; Skeleton: typeof Skeleton; Waveform: typeof Waveform; MiniBars: typeof MiniBars; Sparkline: typeof Sparkline; Media: typeof Media; LiveActivity: typeof LiveActivity; Field: typeof Field; Toast: typeof Toast; Glass: typeof Glass; TopBar: typeof TopBar; Toolbar: typeof Toolbar; Menu: typeof Menu; ApprovalCard: typeof ApprovalCard; Diff: typeof Diff; Scrubber: typeof Scrubber; Dialog: typeof Dialog; SwipeRow: typeof SwipeRow; Screen: typeof Screen; LiveUpdate: typeof LiveUpdate; Logo: typeof Logo; EmptyArt: typeof EmptyArt; Widget: typeof Widget; QuickTile: typeof QuickTile; Transition: typeof Transition } } }
