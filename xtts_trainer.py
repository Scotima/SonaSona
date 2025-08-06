import torch
from torch.utils.data import DataLoader
from torch.nn.utils.rnn import pad_sequence
from trainer.trainer import Trainer
import time

# 👇 custom_collate_fn 먼저 선언
def custom_collate_fn(batch):
    audio_list = [item['audio'].squeeze(0) for item in batch]
    audio_lens = [item['audio_len'] for item in batch]
    audio_padded = pad_sequence(audio_list, batch_first=True, padding_value=0)
    token_ids = [torch.tensor(item['token_id']) for item in batch]
    text_lens = [item['text_len'] for item in batch]
    token_ids_padded = pad_sequence(token_ids, batch_first=True, padding_value=0)
    batch_dict = {
        'audio': audio_padded,
        'audio_len': torch.tensor(audio_lens),
        'token_id': token_ids_padded,
        'text_len': torch.tensor(text_lens),
        'speaker_name': [item['speaker_name'] for item in batch],
        'text': [item['text'] for item in batch],
    }
    return batch_dict

class XttsTrainer(Trainer):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.train_args = args[0]

    def fit(self):
        print("🚀 XTTS 공식 Trainer 기반 학습 시작합니다!")
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(device)
        print(type(self.model))
        optimizer = torch.optim.Adam(self.model.parameters(), lr=self.train_args.lr)
        train_loader = DataLoader(
            self.train_samples,
            batch_size=self.train_args.batch_size,
            shuffle=True,
            collate_fn=custom_collate_fn  # ⭐️ 여기!
        )

        for epoch in range(1, self.train_args.epochs + 1):
            loader_start_time = time.time()
            self.model.train()
            total_loss = 0.0

            for step, batch in enumerate(train_loader):
                print("Batch keys:", batch.keys())
                print("예시 첫 값:", {k: v[0] if hasattr(v, '__getitem__') else v for k, v in batch.items()})
                #break  # 첫 배치만 테스트!
                # 실전에서는 break 제거

        print("✅ XTTS 훈련 루프 종료 (공식 방식)")

    def get_criterion(self, model):
        return None
